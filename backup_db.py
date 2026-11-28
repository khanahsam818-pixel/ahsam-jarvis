#!/usr/bin/env python3
"""AHSAM JARVIS — Database backup helper (v6.7).

Roz chalao (ya cron mein daalo): jarvis.db ki timestamped copy banata hai.

Usage (project folder mein, jahan jarvis.db hai):
  python3 backup_db.py
      backups/jarvis-YYYYMMDD-HHMMSS.db ban jayega.
  python3 backup_db.py --keep 30
      Sirf aakhri 30 backups rakho, purane delete kar do.

DB: DB_PATH env var, warna is script ke folder mein jarvis.db.
Backup folder: is script ke folder mein `backups/`.
Koi password ya key is file mein nahi hai.
"""

import argparse
import os
import sqlite3
import sys
from datetime import datetime

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.getenv("DB_PATH", os.path.join(_SCRIPT_DIR, "jarvis.db"))
BACKUP_DIR = os.path.join(_SCRIPT_DIR, "backups")


def main():
    parser = argparse.ArgumentParser(description="AHSAM JARVIS DB backup (v6.7)")
    parser.add_argument("--keep", type=int, default=30,
                        help="Kitne aakhri backups rakhne hain (default 30, purane delete hote hain)")
    args = parser.parse_args()
    if not os.path.exists(DB_PATH):
        print(f"Database nahi mili: {DB_PATH}")
        print("Pehle app run karein (init_db jarvis.db banata hai), ya DB_PATH check karein.")
        return 1
    os.makedirs(BACKUP_DIR, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = os.path.join(BACKUP_DIR, f"jarvis-{stamp}.db")
    # v6.7: SQLite backup API (direct file copy WAL mode mein mid-write
    # copy kar sakta tha — backup API hamesha consistent backup deta hai).
    try:
        src = sqlite3.connect(DB_PATH)
        dst = sqlite3.connect(dest)
        try:
            src.backup(dst)
        finally:
            dst.close()
            src.close()
    except Exception as e:
        print(f"Backup nahi ban saka: {e}")
        return 1
    size = os.path.getsize(dest)
    print(f"Backup ban gaya: {dest} ({size:,} bytes)")
    # Purane backups saaf karo (sirf aakhri --keep rakho).
    try:
        files = sorted(f for f in os.listdir(BACKUP_DIR)
                       if f.startswith("jarvis-") and f.endswith(".db"))
        if len(files) > args.keep:
            for old in files[:len(files) - args.keep]:
                os.remove(os.path.join(BACKUP_DIR, old))
                print(f"Purana backup delete kar diya: {old}")
    except Exception as e:
        print(f"(Purane backups saaf nahi ho sake: {e})")
    print("\nRestore test (mahine mein ek dafa):")
    print(f"  cp {dest} /tmp/test-restore.db")
    print("  DB_PATH=/tmp/test-restore.db python3 app.py  # phir /api/health check karo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
