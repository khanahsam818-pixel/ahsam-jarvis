# Test Report — v6.9 (28 Dec 2026)

- `test_v69.py`: **104/104 PASS** (pages, public APIs, signup/OTP/login,
  har dashboard tool, library, purchasing pending->approve->Active,
  first-50 band par regular price, account, admin, emoji/purple scan).
  AI/YouTube/email/voice/trends test doubles se chale; live keys wala
  asal jawab deploy ke baad check hoga.
- `simulate_v69.py`: **81,100,800 combinations, 0 fail** (model).
- Responsive Chromium (Chrome engine): 9 public pages x 360/390/430/768/
  1280/1440/1920 + dashboard x 360/390/430/768/1440 — side scroll kahin
  nahi. Screenshots `screenshots/` mein.
- Safari/Firefox asal device test baaki; Ahsam phone/PC test final saboot.

---

# AHSAM JARVIS PRO v6.7 — TEST REPORT (Smoke Tests)

**Date:** 28 Nov 2026 (PKT)
**Version tested:** v6.7 (`~/workspace/jarvis-pro-v6.7/`)
**How:** Flask test client, fresh copy of the app in `/tmp/jarvis-test-app` (test DB never touches the real folder). No live API keys, no SMTP, no network. `send_email` / `send_otp_email` stubbed to return True. Test script: `/tmp/test_v67.py` (venv `/tmp/jarvis-test-venv`, Flask 3.1.3).
**Result: 83/83 tests passed.**

## What was tested

### Public pages (18)
- `/api/health` → `{"ok": true, "version": "v6.7"}`
- `/` → 200, "AHSAM JARVIS", no "ElevenLabs"
- `/robots.txt` → Disallow: /admin, /login, /pro/request
- `/sitemap.xml` → 200
- `/pro` → 200, Rs. 10,000 pricing, no "499", no "Stripe"
- `/about` → 200
- `/privacy` → retention line ("90 din") + identity block
- `/terms` → "har public tool roz 3 dafa" + identity block
- `/refund` → identity block
- `/pro/success` → "Request mil gayi" (no "Pro Activated" contradiction)
- `/login` → Roman Urdu ("Login Karein", no "Welcome back")
- `/signup` → Roman Urdu ("Account banayein")
- `/forgot` → Roman Urdu ("Password bhool gaye?")
- `/reset-password` (no session) → redirect
- `/dashboard`, `/admin`, `/admin/analytics` (logged out) → 302
- `/pro/request` (logged out) → 302 to **/login** (C4 — pehle JSON 401 tha)
- `/tools/analyzer`, `/tools/thumbnail`, `/tools/titles` → 200
- `/verify-otp` (no session) → resume form (I9)

### Auth flow (8)
- Signup → OTP → verify → login → dashboard (trial user: PRO badge + trial banner)
- Dashboard JS fixes present (refreshUsage, copyFallback, Somwaar, Chart guard, useNiche tab switch, voText maxlength)
- No "v6.6" left in dashboard HTML
- `/api/usage` → 0/10 for a new user
- Free user (trial removed) → dashboard shows FREE badge + "0/10" meter

### Critical fixes (7)
- **C1:** `/api/trending` first call → 200 (not 429); 30 calls → 200, 31st → 429 (rate limit enforces correctly)
- **C2:** `/api/ideas`, `/api/analyze`, `/api/trends` fail without keys with **friendly** messages (no ".env"/key names); usage stays **0** after failed calls
- Deterministic tools (subtitles, viral-score) work without AI keys and consume **no** usage
- **C3:** `_activate_pro` renewal extends from old expiry (second activation = first + 30 days, not now + 30 days)

### Pro-only + payments (9)
- Chat / Voiceover / Editor → **403** for free (non-trial) user
- Public analyze without key → clean error, no crash
- `/api/pro/manual` creates request with reference; second submit with new txn ID **updates the same request** (I11 — "Transaction ID update kar diya gaya hai", still 1 pending request)
- `/pro/request` page → Roman Urdu status ("Payment Check Ho Rahi Hai") + PKT date

### Admin (7)
- Admin signup → login → `/admin` loads (search box, "kul" total, confirm dialogs)
- `/admin?q=user@test.com` finds the user (I6)
- `/admin/analytics` loads
- Broadcast (audience=pro) → 302 "Broadcast shuru ho gaya"; audit log records `audience=pro` (I8)

### OTP resume, logout, delete (9)
- **I9:** fresh session → resume form → resume_email restores session → OTP verify works
- **P6:** GET /logout → dashboard (still logged in); POST /logout → /login (logged out)
- **I10:** account delete (confirm DELETE) → user gone + visits email anonymized (0 rows left)

### DB / retention / rate limits (6)
- **I5:** `rate_limited` DB-backed — 3 calls ok, 4th blocked; rows in `rate_limits` table
- **I5 (HTTP):** 12 wrong logins → "Bohat zyada koshishein" block
- **I3:** `_cleanup_old_rows` deletes 90-day-old visits + 180-day-old audit rows
- **I1:** `_today_str()` == PKT date
- **P28:** `idx_pro_requests_reference` unique index exists

### CLI tools (7)
- `approve_pro.py --list` → shows pending request
- `approve_pro.py --approve` → Pro activated (pro_until set)
- `approve_pro.py --approve` again without a paid request → refuses ("Koi paid...")
- `approve_pro.py --list-pro` → shows user; `--revoke` → Pro cleared
- `backup_db.py` → backup created; backup is valid SQLite with users table (P32 — backup API)

### Template static checks (3)
- `/pro` (free user) → txn maxlength=12, "Bhej Di Gayi", `picked` fallback, "Meri Pro Request Dekhein"
- `/verify-otp` (pending session) → `inputmode="numeric"` + `autocomplete="one-time-code"` (P10)
- `/admin` → audience select + "Broadcast Bhejein"

## NOT tested (needs live environment — same as v6.6)
- Real Gemini/YouTube API calls (no keys in test env) — tools tested to key-error level only.
- Real SMTP delivery (stubbed).
- Real browser rendering (JS verified as static text in HTML, not executed).
- Geo lookup against ip-api.com (no network in test env).
- PythonAnywhere deploy itself (not touched — deploy is the owner's one-tiny-step flow).

## Regressions checked
- All v6.6 behaviours kept: 7-day trial, 10/day server-side usage, Pro-only tools, 3-plan pricing, Easypaisa manual flow, admin gating by ADMIN_EMAILS, visitor analytics, My Library, public tools (3/day), OTP flows, CSRF on forms/APIs.
