#!/usr/bin/env python3
"""AHSAM JARVIS — Pro approve helper (console).

Admin ke liye: Easypaisa manual Pro requests dekhein aur approve karein.
Payment check karne ke baad user ko Pro bana dein.

Usage (project folder mein, jahan jarvis.db hai):
  python3 approve_pro.py --list
      Pending aur awaiting_payment requests dikhayein.
  python3 approve_pro.py --approve user@email.com
      Us user ko Pro bana dein (users.is_pro=1) aur uski latest
      Pro request ko 'approved' mark karein.

DB: DB_PATH env var, warna jarvis.db (app.py jaisi hi logic).
Koi password ya key is file mein nahi hai.
"""

import argparse
import os
import sqlite3
import sys

DB_PATH = os.getenv("DB_PATH", "jarvis.db")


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
            "WHERE status IN ('pending', 'awaiting_payment') ORDER BY created_at"
        ).fetchall()
    except sqlite3.OperationalError:
        print("pro_requests table nahi mili. Pehle app run karein (init_db tables banata hai),")
        print(f"ya DB_PATH check karein (abhi: {DB_PATH}).")
        conn.close()
        return 1
    conn.close()
    if not rows:
        print("Koi pending Pro request nahi hai.")
        return 0
    print(f"{len(rows)} pending request(s):\n")
    for r in rows:
        txn = r["txn_id"] or "(abhi payment nahi hui)"
        print(f"- {r['email']} | {r['method']} | txn: {txn} | {r['status']} | {r['created_at']}")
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
        latest = conn.execute(
            "SELECT id, status FROM pro_requests WHERE email=? "
            "AND status IN ('pending', 'awaiting_payment') "
            "ORDER BY id DESC LIMIT 1",
            (email,),
        ).fetchone()
        conn.execute("UPDATE users SET is_pro=1 WHERE email=?", (email,))
        if latest:
            conn.execute(
                "UPDATE pro_requests SET status='approved' WHERE id=?", (latest["id"],)
            )
        conn.commit()
        conn.close()
        name = user["name"] or email
        if latest:
            print(f"Ho gaya! {name} ({email}) ab Pro hai. Request #{latest['id']} approved mark kar di.")
        else:
            print(f"Ho gaya! {name} ({email}) ab Pro hai. (Koi pending request nahi mili, phir bhi Pro activate kar diya.)")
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
