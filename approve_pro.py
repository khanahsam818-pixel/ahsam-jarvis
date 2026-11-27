#!/usr/bin/env python3
"""AHSAM JARVIS — Pro approve helper (console). v6.3

Admin ke liye: Easypaisa manual Pro requests dekhein aur approve karein.
Payment check karne ke baad user ko Pro bana dein.

Usage (project folder mein, jahan jarvis.db hai):
  python3 approve_pro.py --list
      Pending (paid, txn_id wali) requests dikhayein.
  python3 approve_pro.py --approve user@email.com
      Us user ko Pro bana dein (users.is_pro=1) aur uski latest
      'pending' Pro request ko 'approved' mark karein.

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

# v6.3 (M18): DB hamesha is script ke folder se - ghalat folder se chalane par
# khaali/wrong DB nahi khulti.
_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.getenv("DB_PATH", os.path.join(_SCRIPT_DIR, "jarvis.db"))


def connect():
    return sqlite3.connect(DB_PATH)


def list_requests():
    try:
        conn = connect()
    except Exception as e:
        print(f"Database nahi khul saki ({DB_PATH}): {e}")
        return 1
    try:
        conn.row_factory = sqlite3.Row
        rows = conn.execute(
            "SELECT email, method, txn_id, status, created_at FROM pro_requests "
            "WHERE status='pending' ORDER BY created_at"
        ).fetchall()
        awaiting = conn.execute(
            "SELECT COUNT(*) c FROM pro_requests WHERE status='awaiting_payment'"
        ).fetchone()["c"]
    except sqlite3.OperationalError:
        print("pro_requests table nahi mili. Pehle app run karein (init_db tables banata hai),")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1
    conn.close()
    if not rows:
        print("Koi pending (paid) Pro request nahi hai.")
        if awaiting:
            print(f"{awaiting} request(s) 'awaiting_payment' mein hain (payment abhi nahi hui).")
        return 0
    print(f"{len(rows)} pending (paid) request(s):\n")
    for r in rows:
        print(f"- {r['email']} | {r['method']} | txn: {r['txn_id'] or '(nahi)'} | {r['created_at']}")
    if awaiting:
        print(f"\n{awaiting} request(s) 'awaiting_payment' mein bhi hain (payment abhi nahi hui).")
    print("\nApprove karne ke liye: python3 approve_pro.py --approve user@email.com")
    return 0


def approve(email):
    email = (email or "").strip().lower()
    if not email or "@" not in email:
        print("Sahi email likhein, jaise: python3 approve_pro.py --approve user@email.com")
        return 1
    try:
        conn = connect()
    except Exception as e:
        print(f"Database nahi khul saki ({DB_PATH}): {e}")
        return 1
    try:
        conn.row_factory = sqlite3.Row
        user = conn.execute(
            "SELECT email, name, is_pro FROM users WHERE email=?", (email,)
        ).fetchone()
        if not user:
            print(f"User nahi mila: {email} (pehle check karein ke email sahi hai).")
            conn.close()
            return 1
        # v6.3 (M18): sirf 'pending' (paid) request approve hoti hai.
        latest = conn.execute(
            "SELECT id, status FROM pro_requests WHERE email=? "
            "AND status='pending' ORDER BY id DESC LIMIT 1",
            (email,),
        ).fetchone()
        if not latest:
            print(f"Koi paid (pending) request nahi mili: {email}")
            print("Pehle payment check karein (Easypaisa + txn_id), phir dobara try karein.")
            print("Bina paid request ke Pro activate nahi hota.")
            conn.close()
            return 1
        conn.execute("UPDATE users SET is_pro=1 WHERE email=?", (email,))
        conn.execute(
            "UPDATE pro_requests SET status='approved' WHERE id=?", (latest["id"],)
        )
        conn.commit()
        conn.close()
        name = user["name"] or email
        print(f"Ho gaya! {name} ({email}) ab Pro hai. Request #{latest['id']} approved mark kar di.")
        return 0
    except sqlite3.OperationalError:
        print("Table nahi mili (users/pro_requests). Pehle app run karein,")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1


def main():
    parser = argparse.ArgumentParser(description="AHSAM JARVIS Pro approve helper")
    parser.add_argument("--list", action="store_true", help="Pending Pro requests dikhayein")
    parser.add_argument("--approve", metavar="EMAIL", help="User ko Pro bana dein")
    args = parser.parse_args()
    if args.approve:
        return approve(args.approve)
    if args.list:
        return list_requests()
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
