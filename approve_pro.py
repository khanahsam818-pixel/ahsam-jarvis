#!/usr/bin/env python3
"""AHSAM JARVIS — Pro approve helper (console). v6.9

Admin ke liye: Easypaisa manual Pro requests dekhein aur approve karein.
Payment check karne ke baad user ko Pro bana dein (expiry ke saath).

Usage (project folder mein, jahan jarvis.db hai):
  python3 approve_pro.py --list
      Pending (paid, txn_id wali) requests dikhayein (email, plan, amount,
      reference, age ke saath) + awaiting_payment count.
  python3 approve_pro.py --list-pro
      Active Pro users + unki expiry dikhayein.
  python3 approve_pro.py --approve user@email.com [--plan monthly]
      Us user ko Pro bana dein (pro_until = ab + plan duration) aur uski
      latest 'pending' Pro request ko 'approved' mark karein.
      Plans (first-50 offer, 40% off): monthly $36 / approx Rs. 10,000 (30 din),
      six_month $217 / approx Rs. 60,000 (180 din), yearly $434 / approx
      Rs. 120,000 (365 din). Regular: $60 / $362 / $723. Request ki amount
      hi asal hai — CLI sirf fallback price use karta hai.
  python3 approve_pro.py --revoke user@email.com
      Us user ka Pro khatam karein (is_pro=0, pro_until=NULL).

v6.6: approve() ab expiry set karta hai (lifetime Pro khatam). Har action
audit_log mein likha jata hai. /admin page bhi yahi kaam karta hai — CLI
sirf fallback hai.

v6.3 (M18): sirf status='pending' wali request approve hoti hai (payment
hुई + txn_id diya). 'awaiting_payment' wali request ya bina request ke
approve nahi hota - pehle payment check karein. DB hamesha is script ke
folder se khulti hai (DB_PATH env var override kar sakta hai).

DB: DB_PATH env var, warna is script ke folder mein jarvis.db.
Koi password ya key is file mein nahi hai.
"""

import argparse
import os
import sqlite3
import sys
from datetime import datetime, timedelta

# v6.3 (M18): DB hamesha is script ke folder se - ghalat folder se chalane par
# khaali/wrong DB nahi khulti.
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.getenv("DB_PATH", os.path.join(_SCRIPT_DIR, "jarvis.db"))

PLANS = {
    "monthly": {"label": "Monthly", "price": 10000, "days": 30},
    "six_month": {"label": "6 Month", "price": 60000, "days": 180},
    "yearly": {"label": "1 Year", "price": 120000, "days": 365},
}


def connect():
    return sqlite3.connect(DB_PATH)


def _now_s():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def _age(created_at):
    try:
        dt = datetime.strptime(created_at, "%Y-%m-%d %H:%M:%S")
    except Exception:
        try:
            dt = datetime.fromisoformat(created_at)
        except Exception:
            return "?"
    hours = (datetime.now() - dt).total_seconds() / 3600
    if hours < 1:
        return f"{int(hours * 60)}m"
    if hours < 24:
        return f"{int(hours)}h"
    return f"{int(hours // 24)}d {int(hours % 24)}h"


def _audit(conn, actor, action, target):
    try:
        conn.execute(
            "INSERT INTO audit_log (actor, action, target, created_at) VALUES (?, ?, ?, ?)",
            (actor, action, target, _now_s()))
    except Exception as e:
        print(f"(audit log nahi likha ja saka: {e})")


def list_requests():
    try:
        conn = connect()
    except Exception as e:
        print(f"Database nahi khul saki ({DB_PATH}): {e}")
        return 1
    try:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT email, method, txn_id, status, plan, amount, reference, created_at "
            "FROM pro_requests WHERE status IN ('pending', 'awaiting_payment') ORDER BY created_at"
        ).fetchall()
    except sqlite3.OperationalError:
        print("pro_requests table nahi mili. Pehle app run karein (init_db tables banata hai),")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1
    conn.close()
    if not rows:
        print("Koi open Pro request nahi hai.")
        return 0
    pending = [r for r in rows if r["status"] == "pending"]
    awaiting = [r for r in rows if r["status"] == "awaiting_payment"]
    print(f"{len(pending)} pending (paid) + {len(awaiting)} awaiting_payment request(s):\n")
    for r in rows:
        plan = PLANS.get(r["plan"] or "", {})
        print(f"- {r['email']} | {r['status']} | {plan.get('label', r['plan'] or '?')} "
              f"Rs. {r['amount'] or 0:,} | txn: {r['txn_id'] or '(nahi)'} | "
              f"ref: {r['reference'] or '—'} | age: {_age(r['created_at'])} | {r['created_at']}")
    print("\nApprove karne ke liye: python3 approve_pro.py --approve user@email.com --plan monthly")
    return 0


def list_pro():
    try:
        conn = connect()
    except Exception as e:
        print(f"Database nahi khul saki ({DB_PATH}): {e}")
        return 1
    try:
        conn.row_factory = sqlite3.Row
        now_s = _now_s()
        rows = conn.execute(
            "SELECT email, name, plan, amount_paid, pro_until FROM users "
            "WHERE is_pro=1 AND pro_until IS NOT NULL AND pro_until>? ORDER BY pro_until",
            (now_s,)).fetchall()
        expired = conn.execute(
            "SELECT COUNT(*) c FROM users WHERE is_pro=1 AND (pro_until IS NULL OR pro_until<=?)",
            (now_s,)).fetchone()["c"]
    except sqlite3.OperationalError:
        print("users table nahi mili. Pehle app run karein,")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1
    conn.close()
    if not rows:
        print("Koi active Pro user nahi hai.")
    else:
        print(f"{len(rows)} active Pro user(s):\n")
        for r in rows:
            plan = PLANS.get(r["plan"] or "", {})
            print(f"- {r['email']} ({r['name'] or ''}) | {plan.get('label', r['plan'] or '?')} "
                  f"Rs. {r['amount_paid'] or 0:,} | valid until: {r['pro_until']}")
    if expired:
        print(f"\n{expired} user(s) ka Pro expire ho chuka hai (is_pro=1 lekin pro_until guzar gayi).")
    return 0


def approve(email, plan_key):
    email = (email or "").strip().lower()
    plan_key = (plan_key or "monthly").strip().lower()
    if not email or "@" not in email:
        print("Sahi email likhein, jaise: python3 approve_pro.py --approve user@email.com --plan monthly")
        return 1
    if plan_key not in PLANS:
        print(f"Ghalat plan: {plan_key}. Plans: monthly, six_month, yearly.")
        return 1
    plan = PLANS[plan_key]
    try:
        conn = connect()
    except Exception as e:
        print(f"Database nahi khul saki ({DB_PATH}): {e}")
        return 1
    try:
        conn.row_factory = sqlite3.Row
        user = conn.execute(
            "SELECT email, name, is_pro, pro_until FROM users WHERE email=?", (email,)
        ).fetchone()
        if not user:
            print(f"User nahi mila: {email} (pehle check karein ke email sahi hai).")
            conn.close()
            return 1
        # v6.3 (M18): sirf 'pending' (paid) request approve hoti hai.
        latest = conn.execute(
            "SELECT id, status, amount FROM pro_requests WHERE email=? "
            "AND status='pending' ORDER BY id DESC LIMIT 1",
            (email,),
        ).fetchone()
        if not latest:
            print(f"Koi paid (pending) request nahi mili: {email}")
            print("Pehle payment check karein (Easypaisa + txn_id), phir dobara try karein.")
            print("Bina paid request ke Pro activate nahi hota.")
            conn.close()
            return 1
        # v6.7: renewal ho to baaki din zaya nahi hote — nayi validity purani
        # expiry se shuru hoti hai (agar abhi valid hai to).
        current_until = None
        if user["pro_until"]:
            try:
                current_until = datetime.fromisoformat(user["pro_until"])
            except ValueError:
                current_until = None
        now = datetime.now()
        start = current_until if (current_until and current_until > now) else now
        until = start + timedelta(days=plan["days"])
        until_s = until.strftime("%Y-%m-%d %H:%M:%S")
        amount = latest["amount"] or plan["price"]
        conn.execute(
            "UPDATE users SET is_pro=1, pro_until=?, plan=?, amount_paid=? WHERE email=?",
            (until_s, plan_key, amount, email))
        conn.execute(
            "UPDATE pro_requests SET status='approved', approved_at=?, approved_by='cli' WHERE id=?",
            (_now_s(), latest["id"]))
        _audit(conn, "cli", "pro_approve",
               f"{email} plan={plan_key} until={until_s}")
        conn.commit()
        conn.close()
        name = user["name"] or email
        print(f"Ho gaya! {name} ({email}) ab Pro hai — {plan['label']} (Rs. {amount:,}), "
              f"valid until {until.strftime('%d %b %Y')}. Request #{latest['id']} approved mark kar di.")
        return 0
    except sqlite3.OperationalError:
        print("Table nahi mili (users/pro_requests). Pehle app run karein,")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1


def revoke(email):
    email = (email or "").strip().lower()
    if not email or "@" not in email:
        print("Sahi email likhein, jaise: python3 approve_pro.py --revoke user@email.com")
        return 1
    try:
        conn = connect()
    except Exception as e:
        print(f"Database nahi khul saki ({DB_PATH}): {e}")
        return 1
    try:
        conn.row_factory = sqlite3.Row
        user = conn.execute("SELECT email FROM users WHERE email=?", (email,)).fetchone()
        if not user:
            print(f"User nahi mila: {email}")
            conn.close()
            return 1
        conn.execute("UPDATE users SET is_pro=0, pro_until=NULL WHERE email=?", (email,))
        _audit(conn, "cli", "pro_revoke", email)
        conn.commit()
        conn.close()
        print(f"Ho gaya! {email} ka Pro khatam kar diya gaya.")
        return 0
    except sqlite3.OperationalError:
        print("Table nahi mili (users). Pehle app run karein,")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1


def main():
    parser = argparse.ArgumentParser(description="AHSAM JARVIS Pro approve helper (v6.9)")
    parser.add_argument("--list", action="store_true", help="Open Pro requests dikhayein (pending + awaiting_payment)")
    parser.add_argument("--list-pro", action="store_true", help="Active Pro users + expiry dikhayein")
    parser.add_argument("--approve", metavar="EMAIL", help="User ko Pro bana dein (pending request lazmi)")
    parser.add_argument("--plan", metavar="PLAN", default="monthly",
                        choices=["monthly", "six_month", "yearly"],
                        help="Plan: monthly (default), six_month, yearly")
    parser.add_argument("--revoke", metavar="EMAIL", help="User ka Pro khatam karein")
    args = parser.parse_args()
    if args.approve:
        return approve(args.approve, args.plan)
    if args.revoke:
        return revoke(args.revoke)
    if args.list_pro:
        return list_pro()
    if args.list:
        return list_requests()
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
