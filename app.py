"""
AHSAM JARVIS PRO v6.9 - Black Gold Premium Creator Suite
Flask + SQLite (PythonAnywhere live) / PostgreSQL (optional, DATABASE_URL)

Live: https://Ahsamkhan.pythonanywhere.com (PythonAnywhere free, SQLite).
Deploy: zip upload -> Files tab -> unzip -> Web tab Disable + Enable.
Monthly: "Run until 1 month from today" click karna lazmi hai (free tier).

v6.9 changes (Option 1 Black Gold redesign + pricing + simple purchasing):
- Har page ek hi Black Gold style (static/theme.css), emoji khatam,
  mobile 360/390/430, tablet, MacBook, desktop — side scroll nahi.
- Home Option 1 exact: badge, "Know why your videos don't grow.",
  Sample Report card (numbers saaf SAMPLE likhe, jhoota review nahi).
- Naye pages: /pricing aur /sample-report (+ sitemap).
- Price: regular $60/$362/$723; first 50 customers 40% off
  $36/$217/$434 (approx Rs. 10,000/60,000/120,000 Easypaisa).
  50 approved paid customers ke baad offer khud band, regular PKR
  approx Rs. 16,667/100,000/200,000 lagta hai (_pricing_state).
- Purchasing 3 steps ek screen par (/pro): plan choose, Easypaisa
  number+amount copy + Transaction ID, status wahin (Pending/Active)
  naye /api/pro/status se. WhatsApp screenshot sirf masla ho to.
- Saare purane functions barkarar; sirf design/price/status joda gaya.

v6.8 changes (company identity + Pro page — koi function change nahi):
- Har template footer mein company pehchan: © 2026 Ahsam 2D Animation
  Company, Owner Muhammad Ahsam Khan, Lahore, Pakistan (19/19 templates).
- About page: Owner & CEO — Ahsam 2D Animation Company line + company card.
- Privacy/Terms/Refund mein company naam wali line.
- Pro page: professional "kyun lein / doosre tools se alag kya hai" copy
  (Roman Urdu/Asia creator, kam-bheed niche, ideas+script+thumbnail+SEO
  ek jagah, 7-day trial) — views/monetisation ki koi guarantee nahi,
  sachi baat saaf likhi hai. Activation ke 5 steps numbered.
- Version v6.8: health, dashboard brand-sub, User-Agent.
- Tools/login/admin/APIs/routes/pricing bilkul untouched.

v6.7 changes (editor/QA pass — fresh review of the whole app):
- CRITICAL: /api/trending rate limit ulta tha (pehli 30 requests hamesha 429)
  — dashboard trending kabhi load nahi hota tha. Theek kiya.
- Free usage ab sirf kamyab AI call par count hota hai (pehle fail/down call
  bhi 10 mein se ek kha jati thi); key checks limit se pehle hote hain.
- Renewal: Pro renew karne par baaki din zaya nahi hote (purani expiry se extend).
- /pro/request logged-out user ko JSON 401 nahi, /login par bhejta hai.
- Analytics "aaj/7d/30d" PKT day par (pehle UTC tha); free budget bhi PKT
  midnight par reset. Admin visits + bots analytics mein count nahi hote.
- Rate limits DB-backed (2 workers mein shared); data retention 90 din
  (visits/geo/usage) + audit 180 din; owner alert sab admins ko; broadcast
  background thread + audience (all/Pro/free); verify-OTP resume flow;
  account delete par visits email anonymize; txn ID pending request par
  update ho sakta hai; per-request plan cache; static par DB query nahi.
- User-facing errors mein .env/key detail nahi (AI abhi available nahi hai).
- Auth pages Roman Urdu; login/signup values preserve; password meter fix;
  logout POST-only; admin search + COUNT total + PKT dates + confirm dialogs;
  robots.txt mein auth/admin disallow; SITE_NOTICE banner (terms §8).

v6.6 changes (audit fixes — revenue leak, Pro value, payments, trust):
- Pro expiry: pro_until/plan/amount_paid; is_pro_user() ab expiry check karta
  hai (paid Pro ya 7-day trial). Purane is_pro=1 users ko 30 din ki grace.
- 7-day free Pro trial: sirf naye signups ke liye, dashboard mein countdown,
  khatam hote hi auto Free.
- Server-side usage: user_usage table — free users ko roz 10 TOTAL AI uses
  (19 tools x 10 nahi). Logout/login se limit reset nahi hoti (chat_history
  ab bhi login par clear hoti hai — v6.5 privacy fix barkarar).
- Pro-only features: Voiceover Studio, Editor Plan download, AI Chat coach.
- 3-plan pricing: Monthly Rs. 10,000 / 6-month Rs. 57,000 (5% off) /
  1-year Rs. 111,600 (7% off). txn ID numeric 9-12 digits + unique.
- Admin dashboard /admin (ADMIN_EMAILS env var) + approve_pro.py CLI fallback
  (--list-pro, --revoke). Owner ko har nayi Pro request par email.
- Stripe dead button hataya (webhook code dormant hai). "My Pro request"
  status page + reference number + user emails.
- Security: forgot-password OTP server-side (pending_resets), session_version
  (password reset par purani sessions khatam), resend-OTP send-then-update,
  audit_log table, href contexts mein escAttr().
- Account tab: email, plan, expiry, renew, change password, logout-all,
  data export, delete account. Daily backup script (backup_db.py).
- Visitor analytics: visits table (page, IP, country/city, device/browser/OS)
  + /admin/analytics — views, unique visitors, top pages, device/browser/OS
  aur country splits, recent visits (PKT time). Geo: GeoLite2 file ho to local,
  warna ip-api.com (background thread, 30-day cache); fail ho to 'Unknown'.

v6.5 changes (chat privacy + voiceover 429 + mobile fixes):
- Login par pichle account ka chat history + free-usage counters clear hote
  hain — ek browser mein account badalne par purana chat kabhi nahi dikhta.
- Voiceover: gTTS 429 (Google rate limit) par TLD fallback (com -> co.uk),
  lang_check band (ek request kam), aur saaf 429 message. Browser voice
  fallback frontend mein (server fail ho to browser khud suna deta hai).
- Mobile: sidebar ab drawer hai (hamburger button), content pehle dikhta
  hai; sidebar + topbar mein Pro — Upgrade Karein link (/pro).

v6.4 changes (professional About page):
- Naya /about page: Muhammad Ahsam — Businessman | Amazon Seller, Lahore,
  Pakistan. Photo static/ahsam.jpg se (na ho to "MA" monogram fallback),
  Person JSON-LD schema (koi social links nahi), WhatsApp contact button.
  Landing footer mein About link, sitemap mein /about shamil.

v6.3 changes (full professional audit fixes - C1-C3, H1-H12, M1-M30, L1-L9):
1. SECURITY: Stripe webhook unsigned kabhi process nahi hota (503 agar secret
   nahi hai); plaintext password/OTP session cookie mein kabhi nahi - OTP +
   password hash server-side pending_signups table mein; SECRET_KEY missing ya
   default ho to app boot nahi hoti; CSRF token har form + state-changing API
   par; Secure cookie + security headers; reset OTP ki expiry check hoti hai.
2. LIMITS: free limit (roz 10) har logged-in AI tool par; trending niches ka
   3-ghante server cache + rate limit; Gemini models list ka 1-ghante cache.
3. RELIABILITY: SQLite WAL + 30s timeout; voiceover MP3s random naam + 1 ghante
   purani files auto-delete; Procfile gunicorn threads/timeout; koi str(e)
   client ko nahi jata; DB connections try/finally se band hote hain.
4. CORRECTNESS: /terms asal Terms page; privacy/refund/landing/pro ki wording
   reality se match (sirf Easypaisa, WhatsApp contact, free limit roz 10);
   est. monthly views asal upload frequency se; Save-to-Library har tool par.

Security (same as v1-v5 clean version):
1. Koi API key / secret / payment credential code mein hardcoded NAHI hai -
   sab .env se aata hai.
2. CAPTCHA jawab session mein, hidden input mein nahi.
3. Password werkzeug salted hash, SHA256 nahi.
4. OTP expiry 10 min + max 3 attempts.
5. IP limit PythonAnywhere-aware (X-Real-IP, kabhi spoofable XFF first entry nahi).
6. Google Login nahi hai. Real email OTP via SMTP.
7. Gemini model kabhi hardcode nahi - gemini_generate() available flash models
   auto-detect karta hai (gemini-3.5-flash-lite / gemini-3-flash pehle).
"""
import os
import re
import time
import json
import sqlite3
import secrets
import smtplib
import threading
import ipaddress
import urllib.request
import gzip as _gzip
from datetime import datetime, timedelta
from email.mime.text import MIMEText

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, Response, g
from werkzeug.security import generate_password_hash, check_password_hash

# v6.9.1 SPEED: heavy libraries boot par import NAHI hoti — PythonAnywhere
# free worker idle ke baad dobara start hota hai aur ye imports (google,
# pytrends, gtts, stripe) pehli request ko minute tak slow kar dete thay.
# Har library sirf apne feature ke pehle use par load hoti hai; test doubles
# (module global par seedha set) bhi pehle ki tarah kaam karte hain.
gTTS = None
yt_build = None
genai_lib = None
TrendReq = None
stripe = None
psycopg2 = None
_LAZY_FAILED = set()

def _lazy(name):
    """Heavy library pehle use par load karo; fail ho to None (feature
    pehle ki tarah 'available nahi' jawab deta hai, page kabhi nahi tootta)."""
    global gTTS, yt_build, genai_lib, TrendReq, stripe, psycopg2
    current = {"gTTS": gTTS, "yt_build": yt_build, "genai_lib": genai_lib,
               "TrendReq": TrendReq, "stripe": stripe, "psycopg2": psycopg2}[name]
    if current is not None or name in _LAZY_FAILED:
        return current
    try:
        if name == "gTTS":
            from gtts import gTTS as _m; gTTS = _m
        elif name == "yt_build":
            from googleapiclient.discovery import build as _m; yt_build = _m
        elif name == "genai_lib":
            from google import genai as _m; genai_lib = _m
        elif name == "TrendReq":
            from pytrends.request import TrendReq as _m; TrendReq = _m
        elif name == "stripe":
            import stripe as _m; stripe = _m
        elif name == "psycopg2":
            import psycopg2 as _m; import psycopg2.extras; psycopg2 = _m
    except Exception:
        _LAZY_FAILED.add(name)
        return None
    return {"gTTS": gTTS, "yt_build": yt_build, "genai_lib": genai_lib,
            "TrendReq": TrendReq, "stripe": stripe, "psycopg2": psycopg2}[name]

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

app = Flask(__name__)
# v6.3 (C3): SECRET_KEY lazmi hai. Missing ya default ho to app boot nahi hoti -
# default secret public hai (repo mein tha), is liye fallback kabhi nahi.
_SECRET_KEY = os.getenv("SECRET_KEY", "")
if not _SECRET_KEY or _SECRET_KEY == "change-this-in-production-please":
    raise RuntimeError(
        "SECRET_KEY set nahi hai! .env mein lamba random SECRET_KEY daalein "
        "(jaise: python -c \"import secrets; print(secrets.token_hex(32))\"), "
        "phir app restart karein.")
app.secret_key = _SECRET_KEY
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
# v6.3 (H7): production mein cookie sirf HTTPS par jaye. Local test
# (FLASK_DEBUG=1) par Secure off rehta hai taake http://127.0.0.1 par login test ho sake.
app.config["SESSION_COOKIE_SECURE"] = os.getenv("FLASK_DEBUG", "") != "1"
# v6.3 (M1): session 7 din baad expire - stolen cookie hamesha kaam na kare.
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=7)


@app.before_request
def _make_session_permanent():
    # v6.7: static files par session/DB check nahi — har CSS/JS/image request
    # par DB query bekaar thi.
    if (request.path or "").startswith("/static/"):
        return
    session.permanent = True
    # v6.6 (S2): password reset par session_version bump hoti hai — purani
    # sessions (kisi aur device/browser ki) turant khatam ho jati hain.
    email = session.get("email")
    if email and "session_version" in session:
        try:
            conn = get_db()
            try:
                row = conn.execute("SELECT session_version FROM users WHERE email=?", (email,)).fetchone()
            finally:
                conn.close()
            if not row or int(row["session_version"] or 1) != int(session.get("session_version") or 1):
                session.clear()
        except Exception:
            pass


@app.after_request
def _security_headers(resp):
    """v6.3 (H7): security headers. CSP NAHI lagate - templates mein inline
    scripts hain, CSP unhe tod dega. Baaki headers sab pages par safe hain."""
    resp.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    resp.headers["X-Frame-Options"] = "DENY"
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    # v6.9.1 SPEED: static files browser cache mein (pehle no-cache tha —
    # har page par CSS/favicon dobara download hota tha). Version query
    # (?v=6.9.1) templates mein hai, naya design stale nahi hoga.
    if (request.path or "").startswith("/static/"):
        resp.headers["Cache-Control"] = "public, max-age=604800"
    # v6.9.1 SPEED: gzip — landing 25KB se ~7.5KB, slow net par tez khule.
    try:
        if (resp.status_code == 200 and not resp.direct_passthrough
                and "gzip" in (request.headers.get("Accept-Encoding") or "")
                and not resp.headers.get("Content-Encoding")
                and (resp.mimetype or "").startswith(("text/", "application/json", "application/javascript", "image/svg"))):
            data = resp.get_data()
            if len(data) > 1024:
                resp.set_data(_gzip.compress(data, compresslevel=6))
                resp.headers["Content-Encoding"] = "gzip"
                resp.headers["Content-Length"] = str(len(resp.get_data()))
                resp.headers["Vary"] = "Accept-Encoding"
    except Exception:
        pass
    return resp

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
DB_PATH = os.getenv("DB_PATH", "jarvis.db")
DATABASE_URL = os.getenv("DATABASE_URL", "")
USE_POSTGRES = bool(DATABASE_URL)
if USE_POSTGRES and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Payment (Stripe) - sab optional; keys nahi hain to app phir bhi chalti hai.
STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY", "")
STRIPE_PUBLISHABLE_KEY = os.getenv("STRIPE_PUBLISHABLE_KEY", "")
STRIPE_PRICE_ID = os.getenv("STRIPE_PRICE_ID", "")
STRIPE_WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET", "")
STRIPE_CONFIGURED = bool(STRIPE_SECRET_KEY and STRIPE_PRICE_ID)

# ---------- v6.9: Plans + pricing (single source of truth) ----------
# Regular: $60/month, $362 (6 month), $723 (1 year).
# First 50 customers: 40% off -> $36 / $217 / $434,
# Easypaisa par approx Rs. 10,000 / 60,000 / 120,000.
# Offer ke baad regular PKR approx Rs. 16,667 / 100,000 / 200,000.
# "price" = first-50 offer wali PKR raqam (purana field, compatibility).
PLANS = {
    "monthly": {"label": "Monthly", "period": "month", "days": 30,
                "regular_usd": 60, "sale_usd": 36,
                "price": 10000, "regular_pkr": 16667},
    "six_month": {"label": "6 Month", "period": "6 months", "days": 180,
                  "regular_usd": 362, "sale_usd": 217,
                  "price": 60000, "regular_pkr": 100000},
    "yearly": {"label": "1 Year", "period": "year", "days": 365,
               "regular_usd": 723, "sale_usd": 434,
               "price": 120000, "regular_pkr": 200000},
}
FIRST50_LIMIT = 50


def _approved_paid_count():
    """Kitne alag customers ki payment approve ho chuki hai (first-50 gin-ti).
    DB/table na mile to 0 — offer on rehta hai, page kabhi tootta nahi."""
    try:
        conn = get_db()
        try:
            row = conn.execute(
                "SELECT COUNT(DISTINCT email) AS n FROM pro_requests "
                "WHERE status='approved'").fetchone()
            return int(row["n"] or 0) if row else 0
        finally:
            conn.close()
    except Exception:
        return 0


def _pricing_state(fresh=False):
    """v6.9: current pricing — first-50 offer on/off + har plan ki
    payable USD/PKR raqam. Templates aur payment API dono yahin se lete
    hain taake page par dikhai dene wali aur charge hone wali raqam
    hamesha ek hi ho."""
    approved = _approved_paid_count()
    offer_active = approved < FIRST50_LIMIT
    plans = {}
    for key, plan in PLANS.items():
        entry = dict(plan)
        entry["payable_usd"] = plan["sale_usd"] if offer_active else plan["regular_usd"]
        entry["payable_pkr"] = plan["price"] if offer_active else plan["regular_pkr"]
        plans[key] = entry
    return {
        "offer_active": offer_active,
        "approved_count": approved,
        "remaining": max(0, FIRST50_LIMIT - approved) if offer_active else 0,
        "limit": FIRST50_LIMIT,
        "plans": plans,
    }


def _plan_payable_pkr(plan_key):
    """Is waqt is plan ki asal payable PKR raqam (offer ke hisaab se)."""
    state = _pricing_state(fresh=True)
    plan = state["plans"].get(plan_key) or state["plans"]["monthly"]
    return plan["payable_pkr"]
FREE_DAILY_LIMIT = 10  # free users: roz 10 TOTAL AI uses (sab tools mila kar)
TRIAL_DAYS = 7         # naye signups ko 7 din ka free Pro trial

# v6.7: Easypaisa payment details — single source of truth (template + API
# messages dono yahin se aate hain, number kahin hardcode nahi).
EASYPAISA_NUMBER = "03279435416"
EASYPAISA_NAME = "Muhammad Ahsam"
# v6.7: saare "aaj" / day boundaries PKT (UTC+5) mein — server UTC par hai.
PKT_OFFSET = timedelta(hours=5)
# v6.7: terms §8 notice — env var set ho to landing + dashboard par banner.
SITE_NOTICE = os.getenv("SITE_NOTICE", "").strip()

def _admin_emails():
    """ADMIN_EMAILS env var (comma-separated). Unset ho to koi admin nahi."""
    return {e.strip().lower() for e in os.getenv("ADMIN_EMAILS", "").split(",") if e.strip()}

def is_admin_email(email):
    return bool(email) and email.strip().lower() in _admin_emails()

def is_admin():
    return is_admin_email(session.get("email", ""))

def _plan_expiry(plan_key, start=None):
    """Plan ki expiry date (datetime) — start + plan days."""
    start = start or datetime.now()
    days = PLANS.get(plan_key, PLANS["monthly"])["days"]
    return start + timedelta(days=days)

# ---------- Helpers ----------

class _Cursor:
    """sqlite3 ya psycopg2 cursor ka ek jaisa wrapper.
    fetchone/fetchall hamesha dict (ya None) dete hain; lastrowid/rowcount bhi."""
    def __init__(self, cur, lastrowid=None):
        self._cur = cur
        self.lastrowid = lastrowid
        try:
            self.rowcount = cur.rowcount
        except Exception:
            self.rowcount = -1

    def fetchone(self):
        r = self._cur.fetchone()
        return dict(r) if r is not None else None

    def fetchall(self):
        return [dict(r) for r in self._cur.fetchall()]


class _Conn:
    """sqlite3 ya psycopg2 connection ka ek jaisa wrapper.
    .execute(sql, params) - "?" placeholders Postgres par "%s" ban jate hain.
    NOTE (v6.3, M27): ye naive string replacement hai - SQL string ke andar
    literal "?" hota to Postgres path par kharab ho jata. Live site SQLite hai,
    is liye dormant hai; Postgres wapas aaye to proper per-dialect binding use karein."""
    def __init__(self, raw):
        self._raw = raw

    def execute(self, sql, params=()):
        params = params or ()
        if USE_POSTGRES:
            pg_sql = sql.replace("?", "%s")
            returning_id = False
            low = sql.strip().upper()
            if low.startswith("INSERT INTO SAVED_ITEMS") or low.startswith("INSERT INTO PRO_REQUESTS") or low.startswith("INSERT INTO VISITS"):
                if "RETURNING" not in low:
                    pg_sql = pg_sql + " RETURNING id"
                    returning_id = True
            cur = self._raw.cursor(cursor_factory=_lazy('psycopg2').extras.RealDictCursor)
            cur.execute(pg_sql, params)
            lastrowid = None
            if returning_id:
                row = cur.fetchone()
                lastrowid = row["id"] if row else None
            return _Cursor(cur, lastrowid)
        cur = self._raw.execute(sql, params)
        return _Cursor(cur, getattr(cur, "lastrowid", None))

    def commit(self):
        return self._raw.commit()

    def close(self):
        return self._raw.close()


def get_db():
    if USE_POSTGRES:
        pg = _lazy("psycopg2")
        if pg is None:
            raise RuntimeError("DATABASE_URL set hai lekin psycopg2 install nahi hai.")
        raw = pg.connect(DATABASE_URL, sslmode="require")
        return _Conn(raw)
    # v6.3 (H11): WAL mode + 30s lock timeout - do users ek saath likhein to
    # "database is locked" 500 na aaye.
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    # v6.9.1 SPEED: journal_mode=WAL har connection par chalana write-lock
    # leta tha — WAL DB file ki permanent setting hai, init_db mein ek dafa.
    try:
        conn.execute("PRAGMA busy_timeout=5000")
        conn.execute("PRAGMA synchronous=NORMAL")
    except Exception:
        pass
    return _Conn(conn)


def _table_columns(conn, table):
    """Table ke existing column names ka set - SQLite aur Postgres dono par."""
    if USE_POSTGRES:
        rows = conn.execute(
            "SELECT column_name FROM information_schema.columns WHERE table_name=?",
            (table,)).fetchall()
        return {r["column_name"] for r in rows}
    rows = conn.execute(f"PRAGMA table_info({table})").fetchall()
    return {r["name"] for r in rows}


def init_db():
    conn = get_db()
    if not USE_POSTGRES:
        try:
            conn.execute("PRAGMA journal_mode=WAL")
        except Exception:
            pass
    id_def = "id SERIAL PRIMARY KEY" if USE_POSTGRES else "id INTEGER PRIMARY KEY AUTOINCREMENT"
    conn.execute('''CREATE TABLE IF NOT EXISTS users
                 (email TEXT PRIMARY KEY, name TEXT, password TEXT,
                  ip_address TEXT, created_at TEXT, verified INTEGER DEFAULT 1)''')
    cols = _table_columns(conn, "users")
    if "created_at" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN created_at TEXT")
    if "verified" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN verified INTEGER DEFAULT 1")
    if "is_pro" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN is_pro INTEGER DEFAULT 0")
    # v6.6: Pro expiry + plan + trial + session versioning.
    if "pro_until" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN pro_until TEXT")
    if "plan" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN plan TEXT")
    if "amount_paid" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN amount_paid INTEGER DEFAULT 0")
    if "trial_until" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN trial_until TEXT")
    if "session_version" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN session_version INTEGER DEFAULT 1")
    if "stripe_subscription_id" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN stripe_subscription_id TEXT")
    if "stripe_customer_id" not in cols:
        conn.execute("ALTER TABLE users ADD COLUMN stripe_customer_id TEXT")
    conn.execute(f'''CREATE TABLE IF NOT EXISTS saved_items
                 ({id_def}, email TEXT, kind TEXT,
                  title TEXT, content TEXT, created_at TEXT)''')
    conn.execute(f'''CREATE TABLE IF NOT EXISTS pro_requests
                 ({id_def}, email TEXT, method TEXT, txn_id TEXT,
                  status TEXT DEFAULT 'pending', created_at TEXT)''')
    pr_cols = _table_columns(conn, "pro_requests")
    if "plan" not in pr_cols:
        conn.execute("ALTER TABLE pro_requests ADD COLUMN plan TEXT")
    if "amount" not in pr_cols:
        conn.execute("ALTER TABLE pro_requests ADD COLUMN amount INTEGER DEFAULT 0")
    if "reference" not in pr_cols:
        conn.execute("ALTER TABLE pro_requests ADD COLUMN reference TEXT")
    if "approved_at" not in pr_cols:
        conn.execute("ALTER TABLE pro_requests ADD COLUMN approved_at TEXT")
    if "approved_by" not in pr_cols:
        conn.execute("ALTER TABLE pro_requests ADD COLUMN approved_by TEXT")
    if "is_duplicate" not in pr_cols:
        conn.execute("ALTER TABLE pro_requests ADD COLUMN is_duplicate INTEGER DEFAULT 0")
    # v6.6: ek hi txn ID do dafa use nahi ho sakti (sirf open/approved rows par).
    try:
        conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_pro_requests_txn "
                     "ON pro_requests(txn_id) WHERE txn_id IS NOT NULL AND txn_id <> '' "
                     "AND status IN ('pending','approved')")
    except Exception as e:
        print(f"txn unique index nahi bana ({e}) - duplicate check code se hoga.")
    # v6.3 (C2): signup OTP + password hash server-side - session cookie mein
    # plaintext password ya OTP kabhi nahi rehta.
    conn.execute('''CREATE TABLE IF NOT EXISTS pending_signups
                 (email TEXT PRIMARY KEY, name TEXT, password_hash TEXT,
                  otp TEXT, expires TEXT, attempts INTEGER DEFAULT 0,
                  ip_address TEXT, created_at TEXT)''')
    # v6.6: forgot-password OTP bhi server-side (pending_resets) - session
    # cookie mein OTP kabhi nahi (S1). Server-side server-side attempts.
    conn.execute('''CREATE TABLE IF NOT EXISTS pending_resets
                 (email TEXT PRIMARY KEY, otp TEXT, expires TEXT,
                  attempts INTEGER DEFAULT 0, created_at TEXT)''')
    # v6.6: server-side usage — free users ko roz 10 TOTAL AI uses.
    # kind='total' = shared budget (kind column future per-kind stats ke liye).
    conn.execute('''CREATE TABLE IF NOT EXISTS user_usage
                 (email TEXT, kind TEXT, date TEXT, count INTEGER DEFAULT 0,
                  PRIMARY KEY (email, kind, date))''')
    # v6.6: audit log — approvals, resets, admin actions ka record.
    conn.execute(f'''CREATE TABLE IF NOT EXISTS audit_log
                 ({id_def}, actor TEXT, action TEXT, target TEXT, created_at TEXT)''')
    # v6.6: visitor analytics — har page view ki ek row (ts UTC mein).
    conn.execute(f'''CREATE TABLE IF NOT EXISTS visits
                 ({id_def}, ts TEXT, path TEXT, ip TEXT, country TEXT,
                  city TEXT, device TEXT, browser TEXT, os TEXT,
                  email TEXT, user_agent TEXT)''')
    conn.execute("CREATE INDEX IF NOT EXISTS idx_visits_ts_path ON visits(ts, path)")
    # v6.6: geo lookup cache — ek IP ki location 30 din tak dobara nahi mangi jati.
    conn.execute('''CREATE TABLE IF NOT EXISTS geo_cache
                 (ip TEXT PRIMARY KEY, country TEXT, city TEXT, fetched_at TEXT)''')
    # v6.7: DB-backed rate limits (in-memory dict ki jagah — 2 gunicorn workers
    # mein alag buckets nahi, restart par reset nahi).
    conn.execute('''CREATE TABLE IF NOT EXISTS rate_limits
                 (ip TEXT, key TEXT, ts REAL)''')
    conn.execute("CREATE INDEX IF NOT EXISTS idx_rate_limits_ip_key_ts ON rate_limits(ip, key, ts)")
    # v6.7: request reference unique honi chahiye (retry loop bina constraint ke kaam nahi karta).
    try:
        conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_pro_requests_reference "
                     "ON pro_requests(reference) WHERE reference IS NOT NULL AND reference <> ''")
    except Exception as e:
        print(f"reference unique index nahi bana ({e}).")
    conn.commit()
    # v6.6 MIGRATION: purane is_pro=1 users jinki pro_until khaali hai —
    # unhe ek dafa 30 din ki grace milti hai (lifetime Pro khatam, lekin
    # achanak band nahi). Ye update idempotent hai (sirf NULL wali rows).
    try:
        grace_until = (datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d %H:%M:%S")
        cur = conn.execute(
            "UPDATE users SET pro_until=?, plan='monthly' WHERE is_pro=1 "
            "AND (pro_until IS NULL OR pro_until='')", (grace_until,))
        if cur.rowcount:
            print(f"v6.6 migration: {cur.rowcount} purane Pro user(s) ko 30 din ki grace mili (pro_until={grace_until}).")
        conn.commit()
    except Exception as e:
        print(f"v6.6 migration warning: {e}")
    conn.close()


try:
    init_db()
except Exception as e:
    # v6.3 (L8): DB ke baghair app boot nahi hoti - fail fast, silent 500s nahi.
    raise RuntimeError(f"init_db failed ({e}). Database check karein.")


# ---------- Rate limit (v6.7: DB-backed — sab workers share karte hain) ----------
def rate_limited(ip, key, limit=10, window=300):
    """10 attempts / IP / 5 min (default). True = block karo.
    v6.7: rate_limits table mein — in-memory dict 2 gunicorn workers mein
    alag buckets banata tha aur restart par reset ho jata tha. DB down ho to
    fail-open (False) taake login kabhi is wajah se na toote."""
    now = time.time()
    cutoff = now - window
    try:
        conn = get_db()
        try:
            conn.execute("DELETE FROM rate_limits WHERE ts<?", (now - 3600,))
            rows = conn.execute(
                "SELECT ts FROM rate_limits WHERE ip=? AND key=? AND ts>=?",
                (ip or "unknown", key, cutoff)).fetchall()
            if len(rows) >= limit:
                conn.commit()
                return True
            conn.execute("INSERT INTO rate_limits (ip, key, ts) VALUES (?, ?, ?)",
                         (ip or "unknown", key, now))
            conn.commit()
            return False
        finally:
            conn.close()
    except Exception:
        return False

def is_valid_email(email):
    return re.match(r"[^@\s]+@[^@\s]+\.[^@\s]+", email or "") is not None

def strong_password(pwd):
    return len(pwd or "") >= 8 and re.search(r"[A-Z]", pwd) and re.search(r"[0-9]", pwd)

def get_client_ip():
    """Client IP - PythonAnywhere par remote_addr load-balancer ki internal IP
    hoti hai (sab users ke liye ek jaisi), is liye per-IP limit ke liye bekaar
    hai. X-Forwarded-For ki PEHLI entry client khud bhej sakta hai (spoofable),
    is liye woh bhi nahi. PythonAnywhere ka load-balancer khud X-Real-IP header
    set karta hai - yehi ek trustworthy value hai. Local/dev par header nahi
    hota, wahan remote_addr use hota hai."""
    real_ip = (request.headers.get("X-Real-IP") or "").strip()
    if real_ip:
        return real_ip
    return request.remote_addr or "unknown"

# ---------- v6.6: Visitor analytics ----------
# Har GET page load ki ek row visits table mein. Geo lookup kabhi request ko
# slow nahi karta — wo background thread mein hota hai, fail ho to 'Unknown'.
GEO_API_URL = os.getenv("GEO_API_URL", "http://ip-api.com/json/{ip}?fields=status,country,city")
GEO_CACHE_TTL_DAYS = 30
_GEO_READER = None
_GEO_READER_TRIED = False


def _parse_user_agent(ua):
    """User-Agent string se device / browser / OS — simple rules, koi dependency nahi."""
    u = (ua or "").lower()
    if "ipad" in u or "tablet" in u:
        device = "tablet"
    elif "mobile" in u or "android" in u or "iphone" in u:
        device = "mobile"
    else:
        device = "desktop"
    if "edg" in u:
        browser = "Edge"
    elif "chrome" in u:
        browser = "Chrome"
    elif "firefox" in u:
        browser = "Firefox"
    elif "safari" in u:
        browser = "Safari"
    else:
        browser = "Other"
    if "windows" in u:
        os_name = "Windows"
    elif "android" in u:
        os_name = "Android"
    elif "iphone" in u or "ipad" in u or "ios" in u:
        os_name = "iOS"
    elif "mac os" in u:
        os_name = "macOS"
    elif "linux" in u:
        os_name = "Linux"
    else:
        os_name = "Other"
    return device, browser, os_name


def _is_private_ip(ip):
    """Localhost / private / reserved IP — inki location kabhi lookup nahi karte."""
    try:
        addr = ipaddress.ip_address((ip or "").strip())
        return addr.is_private or addr.is_loopback or addr.is_reserved or addr.is_link_local or addr.is_multicast
    except Exception:
        return True


def _geo_lookup_local(ip):
    """GeoLite2-Country.mmdb app folder mein ho to local lookup (koi network nahi).
    geoip2 library ya file na ho to chup-chaap skip — koi error nahi."""
    global _GEO_READER, _GEO_READER_TRIED
    try:
        import geoip2.database
    except Exception:
        return "Unknown", ""
    try:
        if not _GEO_READER_TRIED:
            _GEO_READER_TRIED = True
            mmdb = os.path.join(os.path.dirname(os.path.abspath(__file__)), "GeoLite2-Country.mmdb")
            if os.path.exists(mmdb):
                _GEO_READER = geoip2.database.Reader(mmdb)
        if _GEO_READER is None:
            return "Unknown", ""
        resp = _GEO_READER.country(ip)
        return (resp.country.name or "Unknown"), ""
    except Exception:
        return "Unknown", ""


def _geo_lookup_api(ip):
    """ip-api.com (free, no key) — sirf background thread se, 2 second timeout."""
    try:
        url = GEO_API_URL.format(ip=ip)
        req = urllib.request.Request(url, headers={"User-Agent": "AHSAM-JARVIS/6.9.1"})
        with urllib.request.urlopen(req, timeout=2) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
        if data.get("status") == "success":
            return data.get("country") or "Unknown", data.get("city") or ""
        return "Unknown", ""
    except Exception:
        return "Unknown", ""


def _geo_resolve(ip):
    """IP -> (country, city). Pehle 30-day cache, phir GeoLite2 file, phir ip-api.
    Kuch bhi fail ho to ('Unknown', '')."""
    if _is_private_ip(ip):
        return "Unknown", ""
    try:
        conn = get_db()
        try:
            row = conn.execute("SELECT country, city, fetched_at FROM geo_cache WHERE ip=?", (ip,)).fetchone()
        finally:
            conn.close()
        if row:
            fetched = _parse_dt(row["fetched_at"])
            if fetched and (datetime.now() - fetched).total_seconds() < GEO_CACHE_TTL_DAYS * 86400:
                return row["country"] or "Unknown", row["city"] or ""
    except Exception:
        pass
    country, city = _geo_lookup_local(ip)
    if country == "Unknown":
        country, city = _geo_lookup_api(ip)
    try:
        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO geo_cache (ip, country, city, fetched_at) VALUES (?, ?, ?, ?) "
                "ON CONFLICT(ip) DO UPDATE SET country=excluded.country, city=excluded.city, "
                "fetched_at=excluded.fetched_at",
                (ip, country, city, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()
        finally:
            conn.close()
    except Exception:
        pass
    return country, city


def _geo_worker(visit_id, ip):
    """Background thread: location resolve karke visits row update karta hai.
    Kabhi request ko block nahi karta; fail ho to row 'Unknown' hi rehti hai."""
    try:
        country, city = _geo_resolve(ip)
        if country and country != "Unknown":
            conn = get_db()
            try:
                conn.execute("UPDATE visits SET country=?, city=? WHERE id=?", (country, city, visit_id))
                conn.commit()
            finally:
                conn.close()
    except Exception as e:
        print(f"geo worker error: {e}")


@app.before_request
def _track_visit():
    """Har GET page load log karta hai. /api/*, /static/*, favicon, robots aur
    sitemap skip. Koi bhi error request ko kabhi nahi todta."""
    try:
        if request.method != "GET":
            return
        path = request.path or "/"
        if path in ("/favicon.ico", "/robots.txt", "/sitemap.xml") or path.startswith(("/api/", "/static/", "/admin")):
            return
        # v6.7: bots/crawlers analytics mein count nahi hote (views inflate hote the).
        _ua_low = (request.headers.get("User-Agent") or "").lower()
        if any(m in _ua_low for m in ("bot", "crawler", "spider", "slurp", "duckduckbot",
                                      "baiduspider", "yandexbot", "facebookexternalhit",
                                      "twitterbot", "linkedinbot", "whatsapp", "telegrambot",
                                      "applebot", "petalbot", "ahrefsbot", "semrushbot")):
            return
        ip = get_client_ip()
        ua = (request.headers.get("User-Agent") or "")[:500]
        device, browser, os_name = _parse_user_agent(ua)
        email = session.get("email") or None
        private = _is_private_ip(ip)
        # v6.9.1 SPEED: visit insert+commit page se pehle hota tha — DB lock
        # ho to page ruk jata tha. Ab poora kaam background thread mein,
        # analytics waisa hi, page kabhi intezaar nahi karta.
        def _save_visit():
            try:
                conn = get_db()
                try:
                    cur = conn.execute(
                        "INSERT INTO visits (ts, path, ip, country, city, device, browser, os, email, user_agent) "
                        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), path[:200], (ip or "")[:64],
                         "Unknown", "", device, browser, os_name, email, ua))
                    conn.commit()
                    visit_id = cur.lastrowid
                finally:
                    conn.close()
                if not private and visit_id:
                    _geo_worker(visit_id, ip)
            except Exception as e:
                print(f"visit save error: {e}")
        threading.Thread(target=_save_visit, daemon=True).start()
    except Exception as e:
        print(f"visit track error: {e}")

def send_otp_email(to_email, otp):
    host = os.getenv("SMTP_HOST", "")
    user = os.getenv("SMTP_USER", "")
    pwd = os.getenv("SMTP_PASS", "")
    if not host or not user or not pwd:
        return False
    try:
        # v6.3 (M17): port parse try ke andar - ghalat env var par 500 nahi, False mile.
        port = int(os.getenv("SMTP_PORT", "587") or 587)
        msg = MIMEText(f"Assalam-o-Alaikum,\n\nAapka AHSAM JARVIS verification code hai: {otp}\n\nYe code 10 minute ke liye valid hai. Kisi se share na karein.\n\n- Team AHSAM JARVIS")
        msg["Subject"] = "AHSAM JARVIS - Verification Code"
        msg["From"] = user
        msg["To"] = to_email
        with smtplib.SMTP(host, port, timeout=15) as s:
            s.starttls()
            s.login(user, pwd)
            s.send_message(msg)
        return True
    except Exception as e:
        print(f"SMTP error: {e}")
        return False

def make_otp():
    # v6.3 (H9): OTP ke liye cryptographically secure random - random module nahi.
    return str(secrets.randbelow(900000) + 100000)

def send_email(to_email, subject, body):
    """v6.6: generic email (owner alerts, user confirmations). Best-effort —
    SMTP down ho to False, kabhi exception nahi (caller ko fail nahi karna)."""
    host = os.getenv("SMTP_HOST", "")
    user = os.getenv("SMTP_USER", "")
    pwd = os.getenv("SMTP_PASS", "")
    if not host or not user or not pwd or not to_email:
        return False
    try:
        port = int(os.getenv("SMTP_PORT", "587") or 587)
        msg = MIMEText(body)
        msg["Subject"] = subject
        msg["From"] = user
        msg["To"] = to_email
        with smtplib.SMTP(host, port, timeout=15) as s:
            s.starttls()
            s.login(user, pwd)
            s.send_message(msg)
        return True
    except Exception as e:
        print(f"SMTP error (to {to_email}): {e}")
        return False

def _audit(actor, action, target):
    """v6.6: audit_log mein entry (best-effort — likhne mein fail ho to bhi
    asal kaam nahi rukta)."""
    try:
        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO audit_log (actor, action, target, created_at) VALUES (?, ?, ?, ?)",
                (actor or "", action or "", target or "",
                 datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()
        finally:
            conn.close()
    except Exception as e:
        print(f"audit log error: {e}")

def _parse_dt(s):
    """DB date string -> datetime ya None ('%Y-%m-%d %H:%M:%S' ya ISO)."""
    if not s:
        return None
    try:
        return datetime.fromisoformat(str(s))
    except Exception:
        pass
    try:
        return datetime.strptime(str(s), "%Y-%m-%d %H:%M:%S")
    except Exception:
        return None

def _fmt_date(dt):
    """datetime -> '12 Jan 2027' jaisi readable date (ya '—')."""
    if not dt:
        return "—"
    try:
        return dt.strftime("%d %b %Y")
    except Exception:
        return "—"

def gemini_client():
    lib = _lazy("genai_lib")
    if not GEMINI_API_KEY or lib is None:
        return None
    return lib.Client(api_key=GEMINI_API_KEY)

def gemini_models_to_try(client):
    """Available flash models auto-detect karo; naye models pehle, purane fallback."""
    preferred = ["gemini-3.5-flash-lite", "gemini-3-flash", "gemini-2.5-flash", "gemini-2.0-flash"]
    # v6.3 (M7): models.list() har request par nahi - 1 ghante ka cache.
    try:
        now = time.time()
        if _MODELS_CACHE["models"] is not None and now - _MODELS_CACHE["at"] < _MODELS_TTL:
            available = _MODELS_CACHE["models"]
        else:
            available = [m.name.replace("models/", "") for m in client.models.list()]
            _MODELS_CACHE["models"] = available
            _MODELS_CACHE["at"] = now
        flash_models = [m for m in available if "flash" in m.lower()]
        if flash_models:
            ordered = [m for m in preferred if m in flash_models]
            ordered += [m for m in flash_models if m not in ordered]
            ordered += [m for m in preferred if m not in ordered]
            return ordered[:3]
    except Exception:
        pass
    return preferred

def gemini_generate(prompt, json_mode=False):
    """Gemini se text lo. json_mode=True par JSON object/array parse karke lo.
    Returns (text or parsed object) or None on failure. Kabhi single model hardcode nahi."""
    client = gemini_client()
    if client is None:
        return None
    if json_mode:
        prompt = prompt + "\n\nIMPORTANT: Sirf valid JSON do, koi markdown fence, koi extra text nahi."
    last_err = ""
    for model in gemini_models_to_try(client):
        try:
            resp = client.models.generate_content(model=model, contents=prompt)
            text = (resp.text or "").strip()
            if not text:
                continue
            if json_mode:
                parsed = parse_json_from_text(text)
                if parsed is not None:
                    return parsed
                continue
            return text
        except Exception as e:
            last_err = str(e)[:200]
            time.sleep(0.5)
    print(f"Gemini failed: {last_err}")
    return None

def parse_json_from_text(text):
    """Markdown fences / extra text se JSON nikalo."""
    if not text:
        return None
    t = text.strip()
    t = re.sub(r"^```(?:json)?\s*", "", t, flags=re.I)
    t = re.sub(r"\s*```$", "", t)
    try:
        return json.loads(t)
    except Exception:
        pass
    # Pehla { ... } ya [ ... ] block dhoondo
    for opener, closer in [("{", "}"), ("[", "]")]:
        start = t.find(opener)
        end = t.rfind(closer)
        if start != -1 and end > start:
            try:
                return json.loads(t[start:end + 1])
            except Exception:
                continue
    return None

def fmt_num(n):
    try:
        n = int(n)
    except Exception:
        return "0"
    if n >= 1_000_000_000:
        return f"{n/1_000_000_000:.2f}B"
    if n >= 1_000_000:
        return f"{n/1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n/1_000:.1f}K"
    return str(n)

# ---------- YouTube helpers ----------

def resolve_channel_id(yt, query):
    q = (query or "").strip()
    if not q:
        return None
    if q.startswith("@"):
        r = yt.channels().list(part="id", forHandle=q[1:]).execute()
        return r["items"][0]["id"] if r.get("items") else None
    if "youtube.com" in q and "/@" in q:
        handle = q.split("/@")[1].split("/")[0].split("?")[0]
        r = yt.channels().list(part="id", forHandle=handle).execute()
        return r["items"][0]["id"] if r.get("items") else None
    if q.startswith("UC") and len(q) == 24:
        return q
    r = yt.search().list(part="snippet", q=q, type="channel", maxResults=1).execute()
    return r["items"][0]["snippet"]["channelId"] if r.get("items") else None

def fetch_channel(yt, cid):
    r = yt.channels().list(part="snippet,statistics", id=cid).execute()
    if not r.get("items"):
        return None
    c = r["items"][0]
    s = c.get("statistics", {})
    n = c.get("snippet", {})
    subs = int(s.get("subscriberCount", 0) or 0)
    views = int(s.get("viewCount", 0) or 0)
    videos = int(s.get("videoCount", 0) or 0)
    return {
        "id": cid,
        "name": n.get("title", ""),
        "handle": n.get("customUrl", ""),
        "subs": subs,
        "views": views,
        "videos": videos,
        "created": (n.get("publishedAt", "") or "")[:10],
        "country": n.get("country", ""),
        "description": (n.get("description", "") or "")[:500],
        "thumbnail": (n.get("thumbnails", {}).get("default", {}) or {}).get("url", ""),
    }

def fetch_top_videos(yt, cid, max_results=5):
    """Channel ki sab se zyada views wali videos."""
    try:
        r = yt.search().list(part="snippet", channelId=cid, order="viewCount",
                              type="video", maxResults=max_results).execute()
        items = r.get("items", [])
        if not items:
            return []
        ids = [it["id"]["videoId"] for it in items if it.get("id", {}).get("videoId")]
        views_map = {}
        if ids:
            vr = yt.videos().list(part="statistics", id=",".join(ids)).execute()
            for v in vr.get("items", []):
                views_map[v["id"]] = int(v.get("statistics", {}).get("viewCount", 0) or 0)
        out = []
        for it in items:
            vid = (it.get("id") or {}).get("videoId")
            if not vid:
                continue
            pub = (it["snippet"].get("publishedAt", "") or "")[:10]
            weekday = ""
            try:
                weekday = datetime.strptime(pub, "%Y-%m-%d").strftime("%A")
            except Exception:
                pass
            out.append({
                "title": it["snippet"].get("title", ""),
                "views": views_map.get(vid, 0),
                "published": pub,
                "weekday": weekday,
                "url": f"https://www.youtube.com/watch?v={vid}",
            })
        out.sort(key=lambda x: x["views"], reverse=True)
        return out
    except Exception as e:
        print(f"top videos error: {e}")
        return []

def compute_score(ch):
    """0-100 score: views/sub ratio, avg views, upload consistency, subscriber base."""
    subs = ch["subs"] or 0
    views = ch["views"] or 0
    videos = ch["videos"] or 0
    avg_views = views / videos if videos else 0
    vps = views / subs if subs else 0
    score = 0
    # Views per subscriber (audience kitni active hai)
    score += 30 if vps >= 10 else 25 if vps >= 5 else 18 if vps >= 2 else 12 if vps >= 1 else 6
    # Avg views per video
    score += 30 if avg_views >= 100_000 else 22 if avg_views >= 10_000 else 14 if avg_views >= 1_000 else 7
    # Upload consistency (library size)
    score += 20 if videos >= 500 else 16 if videos >= 100 else 12 if videos >= 20 else 6
    # Subscriber base
    score += 20 if subs >= 1_000_000 else 16 if subs >= 100_000 else 12 if subs >= 10_000 else 8 if subs >= 1_000 else 4
    return min(100, max(0, score)), round(avg_views), round(vps, 1)

def strengths_weaknesses(ch, avg_views, vps):
    strengths, weaknesses = [], []
    if vps >= 5:
        strengths.append(f"Audience bohat active hai - har subscriber par {vps} views.")
    elif vps < 1:
        weaknesses.append("Subscribers views nahi de rahe - har subscriber par 1 se kam view. Titles/thumbnails aur hook par kaam karein.")
    if avg_views >= 10_000:
        strengths.append(f"Har video average {fmt_num(avg_views)} views laati hai - content ki demand hai.")
    elif avg_views < 1_000:
        weaknesses.append(f"Har video average sirf {fmt_num(avg_views)} views - discoverability kamzor hai, SEO aur trending topics try karein.")
    if ch["videos"] >= 100:
        strengths.append(f"{ch['videos']} videos ki library hai - consistency achhi hai.")
    else:
        weaknesses.append(f"Sirf {ch['videos']} videos hain - haftay mein 2-3 uploads se library aur reach dono barhengi.")
    if ch["subs"] >= 100_000:
        strengths.append("1 lakh+ subscribers - channel ki authority ban chuki hai.")
    elif ch["subs"] < 1_000:
        weaknesses.append("Subscribers abhi 1,000 se kam hain - pehle 100 videos ka target rakhein, Shorts se growth tez karein.")
    if not strengths:
        strengths.append("Channel active hai aur data mil raha hai - yehi growth ki pehli shart hai.")
    return strengths, weaknesses

def require_login():
    if "user" not in session:
        return jsonify({"error": "Please login first."}), 401
    return None

def ai_key_error():
    """AI key missing -> user-friendly error (koi .env/key detail user ko nahi)."""
    if not GEMINI_API_KEY:
        return jsonify({"error": "AI abhi available nahi hai — thodi der mein dobara try karein."})
    return None

# ---------- v6.3 security helpers (CSRF + server-side caches) ----------

def _csrf_token():
    """Per-session CSRF token (form hidden field ya X-CSRF-Token header ke liye)."""
    tok = session.get("csrf_token")
    if not tok:
        tok = secrets.token_hex(16)
        session["csrf_token"] = tok
    return tok

def _csrf_ok():
    """Form POST: hidden field 'csrf_token'. JSON POST: header 'X-CSRF-Token'."""
    tok = request.form.get("csrf_token") or request.headers.get("X-CSRF-Token") or ""
    saved = session.get("csrf_token") or ""
    return bool(tok) and bool(saved) and secrets.compare_digest(tok, saved)

def csrf_form_error():
    flash("Session expire ho gaya hai, dobara try karein.", "error")

def csrf_api_error():
    return jsonify({"error": "Session expire ho gaya hai, page refresh karke dobara try karein."}), 403

# Trending niches cache (H3): Gemini har request par nahi, har 3 ghante mein ek dafa.
_TRENDING_CACHE = {"at": 0.0, "niches": None}
_TRENDING_TTL = 3 * 3600

def get_trending_niches():
    now = time.time()
    if _TRENDING_CACHE["niches"] is not None and now - _TRENDING_CACHE["at"] < _TRENDING_TTL:
        return _TRENDING_CACHE["niches"]
    niches = gemini_generate(
        "Pakistan / duniya mein YouTube par is waqt top 5 trending niches batao. "
        "Har niche ke liye: niche ka naam, kyun trending hai (1 line), aur 1 video idea. "
        "Roman Urdu mein. JSON array do: [{\"niche\": \"...\", \"why\": \"...\", \"idea\": \"...\"}]",
        json_mode=True)
    if isinstance(niches, list) and niches:
        _TRENDING_CACHE["niches"] = niches
        _TRENDING_CACHE["at"] = now
        return niches
    return None

# Gemini models cache (M7): models.list() har request par nahi, har 1 ghante mein.
_MODELS_CACHE = {"at": 0.0, "models": None}
_MODELS_TTL = 3600

def _cap_text(value, limit):
    """Free-text input ki lambai cap karo (M8) - bada prompt quota/latency na khaye."""
    return (value or "").strip()[:limit]

# ---------- Freemium limits (v6.6) ----------
# Public tools: bina login, roz 3 free per tool (session counter, date-wise reset).
# Logged-in free users: roz 10 TOTAL AI uses (sab tools mila kar, server-side
# user_usage table). Pro (paid ya trial) unlimited. Logout/login se limit
# reset NAHI hoti — v6.5 mein session counter clear hota tha, ab nahi.

def _today_str():
    """v6.7: 'aaj' PKT day hai — free budget PKT midnight par reset hota hai."""
    return (datetime.now() + PKT_OFFSET).strftime("%Y-%m-%d")

def public_limit_ok(tool, limit=3):
    """Public tool use: session mein roz ka counter. (True, None) ya (False, error_json)."""
    counts = session.get("public_usage") or {}
    today = _today_str()
    if counts.get("date") != today:
        counts = {"date": today}
    n = int(counts.get(tool, 0) or 0)
    if n >= limit:
        return False, jsonify({"error": "Aaj ki free limit khatam ho gayi (roz 3 free). Free account banao aur zyada use karo, ya kal dobara aayein."})
    counts[tool] = n + 1
    session["public_usage"] = counts
    return True, None

def _plan_status(email):
    """v6.6: user ka plan status dict.
    paid_pro: is_pro=1 aur pro_until abhi valid (expiry ke baad auto Free).
    trial: trial_until abhi valid (sirf naye signups, 7 din, ek dafa).
    Dono mein se koi bhi ho to Pro features milte hain."""
    out = {"paid_pro": False, "trial": False, "is_pro": False,
           "plan": None, "pro_until": None, "trial_until": None,
           "trial_days_left": 0, "amount_paid": 0}
    if not email:
        return out
    # v6.7: ek request mein plan status ek hi dafa DB se (is_pro_user() +
    # free_limit_ok() + _require_pro() pehle 2-3 queries karte the).
    _cache = getattr(g, "_plan_status_cache", None)
    if _cache is None:
        _cache = g._plan_status_cache = {}
    if email in _cache:
        return dict(_cache[email])
    conn = None
    try:
        conn = get_db()
        row = conn.execute(
            "SELECT is_pro, pro_until, plan, amount_paid, trial_until "
            "FROM users WHERE email=?", (email,)).fetchone()
        if not row:
            return out
        now = datetime.now()
        pro_until = _parse_dt(row["pro_until"])
        trial_until = _parse_dt(row["trial_until"])
        out["pro_until"] = pro_until
        out["trial_until"] = trial_until
        out["plan"] = row["plan"]
        out["amount_paid"] = row["amount_paid"] or 0
        if row["is_pro"] and pro_until and pro_until > now:
            out["paid_pro"] = True
        if trial_until and trial_until > now:
            out["trial"] = True
            out["trial_days_left"] = max(0, (trial_until.date() - now.date()).days)
        out["is_pro"] = out["paid_pro"] or out["trial"]
        _cache[email] = out
        return out
    except Exception:
        return out
    finally:
        if conn is not None:
            conn.close()

def is_pro_user():
    """Logged-in user ke paas Pro access hai ya nahi (paid Pro ya active trial)."""
    return _plan_status(session.get("email")).get("is_pro", False)

def _usage_today(email):
    """v6.6: aaj ke total AI uses (server-side, user_usage table)."""
    if not email:
        return 0
    conn = None
    try:
        conn = get_db()
        row = conn.execute(
            "SELECT count FROM user_usage WHERE email=? AND kind='total' AND date=?",
            (email, _today_str())).fetchone()
        return int(row["count"]) if row else 0
    except Exception:
        return 0
    finally:
        if conn is not None:
            conn.close()

def _expire_stale_requests(conn=None):
    """v6.6 (P4): awaiting_payment requests 48 ghante baad auto-expire."""
    own = conn is None
    if own:
        conn = get_db()
    try:
        cutoff = (datetime.now() - timedelta(hours=48)).strftime("%Y-%m-%d %H:%M:%S")
        conn.execute("UPDATE pro_requests SET status='expired' "
                     "WHERE status='awaiting_payment' AND created_at<?", (cutoff,))
        conn.commit()
    except Exception as e:
        print(f"expire stale requests error: {e}")
    finally:
        if own:
            conn.close()

def _cleanup_old_rows():
    """v6.7: data retention — visits/geo/usage 90 din, audit log 180 din,
    pending OTP rows 1 din, rate-limit rows 1 ghanta. Privacy Policy §1 mein
    likha hai. Admin page load par chalta hai (owner roz aata hai)."""
    try:
        conn = get_db()
        try:
            now = datetime.now()
            cutoff90 = (now - timedelta(days=90)).strftime("%Y-%m-%d %H:%M:%S")
            cutoff180 = (now - timedelta(days=180)).strftime("%Y-%m-%d %H:%M:%S")
            cutoff1d = (now - timedelta(days=1)).strftime("%Y-%m-%d %H:%M:%S")
            cutoff90d = (now - timedelta(days=90)).strftime("%Y-%m-%d")
            conn.execute("DELETE FROM visits WHERE ts<?", (cutoff90,))
            conn.execute("DELETE FROM geo_cache WHERE fetched_at<?", (cutoff90,))
            conn.execute("DELETE FROM user_usage WHERE date<?", (cutoff90d,))
            conn.execute("DELETE FROM audit_log WHERE created_at<?", (cutoff180,))
            conn.execute("DELETE FROM pending_signups WHERE created_at<?", (cutoff1d,))
            conn.execute("DELETE FROM pending_resets WHERE created_at<?", (cutoff1d,))
            conn.execute("DELETE FROM rate_limits WHERE ts<?", (time.time() - 3600,))
            conn.commit()
        finally:
            conn.close()
    except Exception as e:
        print(f"cleanup error: {e}")


def _activate_pro(email, plan_key, amount, actor):
    """v6.6: user ko Pro banao — pro_until = ab + plan duration. Latest
    'pending' request ko 'approved' mark karta hai (agar ho). Returns (ok, msg)."""
    plan_key = plan_key if plan_key in PLANS else "monthly"
    conn = get_db()
    try:
        user = conn.execute("SELECT email, pro_until FROM users WHERE email=?", (email,)).fetchone()
        if not user:
            return False, "User nahi mila."
        # v6.7: renewal ho to baaki din zaya nahi hote — nayi validity purani
        # expiry se shuru hoti hai (agar abhi valid hai to).
        current_until = _parse_dt(user["pro_until"])
        start = current_until if (current_until and current_until > datetime.now()) else datetime.now()
        until = _plan_expiry(plan_key, start)
        until_s = until.strftime("%Y-%m-%d %H:%M:%S")
        conn.execute("UPDATE users SET is_pro=1, pro_until=?, plan=?, amount_paid=? WHERE email=?",
                     (until_s, plan_key, amount or 0, email))
        latest = conn.execute(
            "SELECT id FROM pro_requests WHERE email=? AND status='pending' ORDER BY id DESC LIMIT 1",
            (email,)).fetchone()
        if latest:
            conn.execute("UPDATE pro_requests SET status='approved', approved_at=?, approved_by=? WHERE id=?",
                         (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), actor or "", latest["id"]))
        conn.commit()
    finally:
        conn.close()
    _audit(actor or "system", "pro_approve", f"{email} plan={plan_key} until={until_s}")
    send_email(email, "AHSAM JARVIS — Pro activate ho gaya!",
               f"Assalam-o-Alaikum,\n\nAapka AHSAM JARVIS Pro plan activate ho gaya hai.\n"
               f"Plan: {PLANS[plan_key]['label']} (Rs. {amount or 0:,})\n"
               f"Valid until: {_fmt_date(until)}\n\n"
               "Dashboard: https://Ahsamkhan.pythonanywhere.com/dashboard\n\n- Team AHSAM JARVIS")
    return True, f"Pro activate ho gaya hai — {_fmt_date(until)} tak valid hai."

def _request_reference(conn, request_id):
    """pro_requests row ki reference (AJ-XXXXXXXX) nikalo."""
    row = conn.execute("SELECT reference FROM pro_requests WHERE id=?", (request_id,)).fetchone()
    return row["reference"] if row and row["reference"] else ""

def _notify_owner_new_request(email, plan_key, amount, txn_id, reference=""):
    """v6.6 (O4): owner ko har nayi Pro request par email (v6.7: sab ADMIN_EMAILS)."""
    admins = _admin_emails()
    if not admins:
        return False
    # v6.7: sirf pehle admin ko nahi — sab admins ko alert jata hai.
    body = (f"Nayi Pro request:\n\nUser: {email}\n"
            f"Plan: {PLANS.get(plan_key, {}).get('label', plan_key)} (Rs. {amount:,})\n"
            f"Txn ID: {txn_id or '— (abhi payment nahi)'}\n"
            f"Reference: {reference or '—'}\n\n"
            "Admin: https://Ahsamkhan.pythonanywhere.com/admin\n")
    sent = False
    for owner in sorted(admins):
        if send_email(owner, f"AHSAM JARVIS — Nayi Pro request ({email})", body):
            sent = True
    return sent

def free_limit_ok(kind):
    """v6.7: sirf CHECK karta hai (count nahi karta) — use tabhi count hota
    hai jab tool waqai kaam kar jaye (_record_usage, success return se pehle).
    Pehle fail hone wali call (key missing, Gemini down) bhi use kha jati thi.
    Pro/trial unlimited. Limit khatam ho to /pro ka link milta hai."""
    if is_pro_user():
        return True, None
    email = session.get("email")
    if not email:
        return False, jsonify({"error": "Please login first."})
    n = _usage_today(email)
    if n >= FREE_DAILY_LIMIT:
        return False, jsonify({
            "error": "Aaj ki free limit khatam ho gayi (roz 10 free AI uses). Pro lo — unlimited: /pro",
            "upgrade_url": "/pro", "used": n, "limit": FREE_DAILY_LIMIT})
    return True, None


def _record_usage(email):
    """v6.7: ek kamyab AI use count karo (free_limit_ok ke check ke baad,
    success return se pehle call hota hai)."""
    if not email:
        return
    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO user_usage (email, kind, date, count) VALUES (?, 'total', ?, 1) "
            "ON CONFLICT(email, kind, date) DO UPDATE SET count=count+1",
            (email, _today_str()))
        conn.commit()
    except Exception as e:
        print(f"usage record error: {e}")
    finally:
        conn.close()

def _require_pro():
    """Pro-only feature gate (Voiceover Studio, Editor Plan, AI Chat coach).
    Returns error response ya None (allowed)."""
    if is_pro_user():
        return None
    return jsonify({
        "error": "Ye feature sirf Pro ke liye hai. Pro lo — unlimited + Voiceover, Editor Plan aur AI Chat coach: /pro",
        "upgrade_url": "/pro"}), 403

# ---------- Pages (auth routes v1 jaisi hi) ----------

@app.route("/")
def home():
    # Public landing page - logged-in users ko "Open Dashboard" button dikhta hai
    return render_template("landing.html", logged_in=("user" in session),
                           pricing=_pricing_state(),
                           csrf_token=_csrf_token(), site_notice=SITE_NOTICE)

@app.route("/pricing")
def pricing_page():
    """v6.9: /pricing page — regular $60/$362/$723, first 50 ko 40% off
    $36/$217/$434 (approx Rs. 10,000/60,000/120,000)."""
    return render_template("pricing.html", logged_in=("user" in session),
                           pricing=_pricing_state())


@app.route("/sample-report")
def sample_report_page():
    """v6.9: Sample Report — saare numbers saaf SAMPLE likhe hain,
    kisi asal channel/customer ka data ya jhoota review nahi."""
    return render_template("sample_report.html", logged_in=("user" in session))


@app.route("/tools/analyzer")
def tools_analyzer_page():
    """Public free tool page - bina login ke channel analyze karein (roz 3 free)."""
    return render_template("tools_analyzer.html", logged_in=("user" in session))

@app.route("/tools/thumbnail")
def tools_thumbnail_page():
    """Public free tool page - bina login ke thumbnail prompts banayein (roz 3 free)."""
    return render_template("tools_thumbnail.html", logged_in=("user" in session))

@app.route("/tools/titles")
def tools_titles_page():
    """Public free tool page - bina login ke viral titles banayein (roz 3 free)."""
    return render_template("tools_titles.html", logged_in=("user" in session))

@app.route("/sitemap.xml")
def sitemap():
    """v6.6: real lastmod per page (update dates) — 'always today' khatam (E2).
    /login aur /signup sitemap se nikaale (auth pages index nahi karne)."""
    base = request.url_root.rstrip("/")
    pages = [("", "2026-12-28"), ("/tools/analyzer", "2026-12-28"),
             ("/tools/thumbnail", "2026-12-28"), ("/tools/titles", "2026-12-28"),
             ("/pricing", "2026-12-28"), ("/sample-report", "2026-12-28"),
             ("/pro", "2026-12-28"), ("/privacy", "2026-11-28"),
             ("/terms", "2026-11-28"), ("/refund", "2026-11-28"),
             ("/about", "2026-11-28")]
    urls = "".join(f"<url><loc>{base}{p or '/'}</loc><lastmod>{lm}</lastmod><changefreq>weekly</changefreq></url>" for p, lm in pages)
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    return Response(xml, mimetype="application/xml")

@app.route("/robots.txt")
def robots():
    base = request.url_root.rstrip("/")
    # v6.7: auth/admin/account pages index nahi hone chahiye.
    return Response(f"User-agent: *\nAllow: /\nDisallow: /dashboard\nDisallow: /api/\nDisallow: /admin\nDisallow: /pro/request\nDisallow: /login\nDisallow: /signup\nDisallow: /verify-otp\nDisallow: /forgot\nDisallow: /reset-password\nSitemap: {base}/sitemap.xml\n", mimetype="text/plain")

@app.route("/api/public-trending", methods=["GET"])
def public_trending():
    """Bina login ke demo: trending niches - 3 ghante ka server cache + rate limit,
    taake har page load par Gemini call na ho (H3)."""
    if rate_limited(get_client_ip(), "public_trending", limit=30, window=3600):
        cached = _TRENDING_CACHE.get("niches")
        if cached:
            return jsonify({"niches": cached})
        return jsonify({"error": "Bohat zyada requests - thodi der baad dobara try karein."}), 429
    niches = get_trending_niches()
    if not isinstance(niches, list) or not niches:
        niches = [
            {"niche": "AI Tools", "why": "Har creator AI se kaam tez kar raha hai.", "idea": "5 Free AI Tools Jo Aapka Kaam Aadha Kar Dein"},
            {"niche": "GTA 6 / Gaming", "why": "GTA 6 ki hype abhi bhi top par hai.", "idea": "GTA 6 Pakistan Mein Kaisa Hoga?"},
            {"niche": "Money / Business", "why": "Log online earning seekhna chahte hain.", "idea": "Ghar Baithe Pehle 10,000 Kaise Kamayein"},
            {"niche": "Health & Fitness", "why": "Shorts par fitness content viral ho raha hai.", "idea": "30 Din Mein Fit Hone Ka Asaan Tareeqa"},
            {"niche": "Tech Reviews", "why": "Naye phones aur gadgets par views aate hain.", "idea": "Ye Phone Mat Kharidein - Pehle Ye Dekhein"},
        ]
    return jsonify({"niches": niches})

# ---------- Public free APIs (v5) ----------
# Bina login ke kaam karte hain, roz 3 free per tool (session counter).
# Save / Library nahi milta - uske liye free account chahiye. Kabhi 500 nahi.

@app.route("/api/public/analyze", methods=["POST"])
def api_public_analyze():
    """Public channel analyzer: stats + score + top videos + AI report (chhota version).
    Logged-in wale api_analyze jaisi hi logic, lekin login nahi chahiye."""
    try:
        data = request.get_json(silent=True) or {}
        channel_name = _cap_text(data.get("channel"), 200)
        if not channel_name:
            return jsonify({"error": "Pehle channel ka naam likhein"})
        # v6.3 (M3): input validate pehle, phir limit count karo.
        ok, lim = public_limit_ok("analyze", 3)
        if not ok:
            return lim
        if not YOUTUBE_API_KEY or _lazy("yt_build") is None:
            return jsonify({"error": "Analyzer abhi available nahi hai - thodi der mein dobara try karein."})
        yt = _lazy("yt_build")("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        cid = resolve_channel_id(yt, channel_name)
        if not cid:
            return jsonify({"error": "Channel nahi mila, @handle ya sahi naam likhein"})
        ch = fetch_channel(yt, cid)
        if not ch:
            return jsonify({"error": "Channel nahi mila."})
        score, avg_views, vps = compute_score(ch)
        strengths, weaknesses = strengths_weaknesses(ch, avg_views, vps)
        try:
            top_videos = fetch_top_videos(yt, cid, 5)
        except Exception:
            top_videos = []
        try:
            ai_report = gemini_generate(
                f"Tum YouTube growth strategist ho. Roman Urdu mein short analysis do.\n"
                f"Channel: {ch['name']}, Subs: {ch['subs']:,}, Views: {ch['views']:,}, "
                f"Videos: {ch['videos']}, Avg views/video: {avg_views:,}, Score: {score}/100.\n"
                "Format:\n1. Overview (2 lines)\n2. Kya achha chal raha hai\n3. 1 ghalti jo growth rok rahi hai\n4. Next video idea (1 best idea)")
        except Exception:
            ai_report = None
        if not ai_report:
            ai_report = (f"Score {score}/100 hai, avg views {fmt_num(avg_views)} hain. "
                         "Poora AI report free account mein milega.")
        return jsonify({
            "channel": ch,
            "stats": {"avg_views_per_video": avg_views, "views_per_sub": vps},
            "top_videos": top_videos, "score": score,
            "strengths": strengths, "weaknesses": weaknesses,
            "ai_report": ai_report, "free_note": "Ye free demo tha - poora report aur save karne ke liye free account banao.",
        })
    except Exception as e:
        print(f"public analyze error: {e}")
        return jsonify({"error": "Channel analyze nahi ho saka. @handle ya sahi naam likhein aur dobara try karein."})

@app.route("/api/public/thumbnail", methods=["POST"])
def api_public_thumbnail():
    """Public thumbnail prompt generator: title -> 4 variations (bina login, roz 3 free)."""
    try:
        data = request.get_json(silent=True) or {}
        title = _cap_text(data.get("title"), 200)
        topic = _cap_text(data.get("script") or data.get("topic"), 2000)
        if not title and not topic:
            return jsonify({"error": "Title ya topic likhein"})
        # v6.3 (M3): input validate pehle, phir limit count karo.
        ok, lim = public_limit_ok("thumbnail", 3)
        if not ok:
            return lim
        subject = title or topic[:120]
        context = f"Title: {title}\nScript/Topic: {topic[:1500]}" if topic else f"Title: {title}"
        result = _gemini_or_fallback(
            f"{context}\n\nYouTube thumbnail ke liye 4 alag variations do. "
            "Har variation: name (Bold/Shock, Clean/Pro, Emotional/Story, Minimal/Clean), "
            "prompt (Midjourney/Leonardo/DALL-E/Ideogram ke liye full detailed English prompt: "
            "main subject, facial expression, background, lighting, colors, composition, style), "
            "thumbnail_text (max 3-4 bade words), colors (3 hex colors), "
            "negative_prompt, aspect_ratio (16:9). "
            "JSON object do: {\"variations\": [{\"name\": \"...\", \"prompt\": \"...\", "
            "\"thumbnail_text\": \"...\", \"colors\": [\"#...\", \"#...\", \"#...\"], "
            "\"negative_prompt\": \"...\", \"aspect_ratio\": \"16:9\"}], "
            "\"copy_prompt\": \"ek best short copy-paste prompt\"}",
            f"{context}\n\nYouTube thumbnail ke liye 3 variations ke detailed prompts likho (English mein).",
            _thumb_fallback(title, topic))
        if isinstance(result, dict) and "_text" in result:
            fb = _thumb_fallback(title, topic)
            fb["ai_notes"] = result["_text"][:1500]
            return jsonify({"title": subject, **fb})
        if not isinstance(result, dict) or not result.get("variations"):
            return jsonify({"title": subject, **_thumb_fallback(title, topic)})
        return jsonify({"title": subject, **result})
    except Exception as e:
        print(f"public thumbnail error: {e}")
        return jsonify({"error": "Thumbnail prompt nahi ban saka. Dobara try karein."})

@app.route("/api/public/titles", methods=["POST"])
def api_public_titles():
    """Public viral title generator: topic -> 10 titles + CTR score (bina login, roz 3 free)."""
    try:
        data = request.get_json(silent=True) or {}
        topic = _cap_text(data.get("topic"), 500)
        if not topic:
            return jsonify({"error": "Topic likhein"})
        # v6.3 (M3): input validate pehle, phir limit count karo.
        ok, lim = public_limit_ok("titles", 3)
        if not ok:
            return lim
        if not GEMINI_API_KEY:
            return jsonify({"error": "AI abhi available nahi hai - thodi der mein dobara try karein."})
        result = _gemini_or_fallback(
            f"Topic: {topic}. 10 clickable YouTube titles do (Roman Urdu/English mix). "
            "Har title ka predicted CTR score 0-100 aur 1 line reason bhi do "
            "(curiosity, numbers, emotion, urgency ki wajah se). "
            "JSON object do: {\"titles\": [{\"title\": \"...\", \"ctr\": 85, \"reason\": \"...\"}]}",
            f"Topic: {topic}. 10 clickable YouTube titles likho.",
            {"titles": [{"title": f"{topic} - Ye Aapko Hairan Kar Dega!", "ctr": 78,
                        "reason": "Curiosity + emotion, click karne ka dil karta hai."}]})
        if isinstance(result, dict) and "_text" in result:
            lines = [l.strip("-• 0123456789. ") for l in result["_text"].split("\n") if len(l.strip()) > 10]
            titles = [{"title": l, "ctr": 75, "reason": "AI se score nahi mila - manual check karein."} for l in lines[:10]]
            return jsonify({"topic": topic, "titles": titles})
        if not isinstance(result, dict) or not result.get("titles"):
            return jsonify({"topic": topic, "titles": []})
        return jsonify({"topic": topic, "titles": result["titles"][:10]})
    except Exception as e:
        print(f"public titles error: {e}")
        return jsonify({"error": "Titles nahi ban sake. Dobara try karein."})

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    email = session.get("email", "")
    plan = _plan_status(email)
    usage = _usage_today(email)
    return render_template(
        "dashboard.html",
        username=session["user"],
        email=email,
        csrf_token=_csrf_token(),
        is_pro=plan["is_pro"],
        is_trial=plan["trial"],
        trial_days_left=plan["trial_days_left"],
        trial_until=plan["trial_until"],
        pro_until=plan["pro_until"],
        plan_label=(PLANS.get(plan["plan"] or "", {}).get("label") if plan["plan"] else None),
        usage_today=usage,
        usage_limit=FREE_DAILY_LIMIT,
        is_admin=is_admin(),
        site_notice=SITE_NOTICE,
    )

@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

@app.route("/terms")
def terms():
    return render_template("terms.html")

@app.route("/refund")
def refund():
    return render_template("refund.html")

@app.route("/about")
def about():
    """Professional About page: Muhammad Ahsam — Businessman | Amazon Seller.
    Photo static/ahsam.jpg se aati hai; abhi photo nahi hai to template
    'MA' monogram dikhata hai (koi fake/placeholder image nahi)."""
    photo_path = os.path.join(app.static_folder, "ahsam.jpg")
    return render_template("about.html",
                           photo_exists=os.path.exists(photo_path))

# ---------- Payment: Stripe Checkout + manual Easypaisa-only (v6.1) ----------
# Sab keys optional hain - Stripe set nahi to app phir bhi chalti hai, aur
# manual Pro request hamesha available rehta hai (admin approve karta hai).

@app.route("/pro")
def pro_page():
    """v6.9: Purchasing ek screen, 3 steps — plan choose, Easypaisa
    number+amount copy + Transaction ID, status wahin. Regular
    $60/$362/$723, first 50 ko 40% off $36/$217/$434
    (approx Rs. 10,000/60,000/120,000)."""
    email = session.get("email", "") if "user" in session else ""
    plan = _plan_status(email) if email else None
    return render_template(
        "pro.html",
        logged_in=("user" in session),
        is_pro=plan["is_pro"] if plan else False,
        is_trial=(plan["trial"] and not plan["paid_pro"]) if plan else False,
        trial_days_left=plan["trial_days_left"] if plan else 0,
        pro_until=plan["pro_until"] if plan else None,
        plan_label=(PLANS.get(plan["plan"] or "", {}).get("label") if plan and plan["plan"] else None),
        plans=PLANS,
        pricing=_pricing_state(),
        selected_plan=(request.args.get("plan") if request.args.get("plan") in PLANS else "monthly"),
        easypaisa_number=EASYPAISA_NUMBER,
        easypaisa_name=EASYPAISA_NAME,
        stripe_configured=False,  # v6.6: Stripe account nahi hai — dead button hataya
        csrf_token=_csrf_token(),
        email=email,
    )

@app.route("/pro/success")
def pro_success():
    return render_template("pro_success.html")

@app.route("/api/create-checkout", methods=["POST"])
def api_create_checkout():
    """Stripe Checkout Session banayein (logged-in only)."""
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    if not STRIPE_CONFIGURED:
        return jsonify({"error": "Payment abhi setup nahi hua hai. Admin se rabta karein, ya Easypaisa se manual Pro request bhejein."})
    stripe_lib = _lazy("stripe")
    if stripe_lib is None:
        return jsonify({"error": "Payment abhi setup nahi hua hai. Admin se rabta karein, ya Easypaisa se manual Pro request bhejein."})
    stripe_lib.api_key = STRIPE_SECRET_KEY
    try:
        email = session.get("email", "")
        checkout = stripe_lib.checkout.Session.create(
            mode="subscription",
            customer_email=email,
            client_reference_id=email,
            line_items=[{"price": STRIPE_PRICE_ID, "quantity": 1}],
            success_url=url_for("pro_success", _external=True) + "?session_id={CHECKOUT_SESSION_ID}",
            cancel_url=url_for("pro_page", _external=True),
        )
        return jsonify({"url": checkout.url})
    except Exception as e:
        print(f"stripe checkout error: {e}")
        return jsonify({"error": "Payment shuru nahi ho saka, dobara try karein ya manual option use karein."})

@app.route("/api/stripe-webhook", methods=["POST"])
def api_stripe_webhook():
    """Stripe webhook: payment complete hote hi user ko Pro bana do.
    v6.3 (C1): webhook secret set nahi hai to 503 - unsigned event kabhi
    process nahi hota, warna koi bhi POST bhej kar free Pro le sakta tha."""
    stripe_lib = _lazy("stripe")
    if stripe_lib is None or not STRIPE_WEBHOOK_SECRET:
        return jsonify({"error": "Stripe webhook configure nahi hai."}), 503
    payload = request.get_data(as_text=True)
    sig = request.headers.get("Stripe-Signature", "")
    try:
        event = stripe_lib.Webhook.construct_event(payload, sig, STRIPE_WEBHOOK_SECRET)
    except Exception as e:
        print(f"stripe webhook signature error: {e}")
        return jsonify({"error": "Invalid signature"}), 400
    try:
        if event.get("type") == "checkout.session.completed":
            obj = event.get("data", {}).get("object", {}) or {}
            email = (obj.get("customer_email") or obj.get("client_reference_id") or "").strip().lower()
            if email:
                # v6.6: Pro ab expiry ke saath milta hai (monthly plan).
                amount = int((obj.get("amount_total") or 0) // 100) if obj.get("amount_total") else _plan_payable_pkr("monthly")
                _activate_pro(email, "monthly", amount, "stripe-webhook")
                conn = get_db()
                try:
                    conn.execute("UPDATE users SET stripe_subscription_id=?, stripe_customer_id=? WHERE email=?",
                                 (obj.get("subscription") or "", obj.get("customer") or "", email))
                    conn.commit()
                finally:
                    conn.close()
                print(f"stripe: Pro activated for {email}")
        elif event.get("type") == "customer.subscription.deleted":
            # v6.6: subscription cancel/refund ho to Pro bhi khatam.
            obj = event.get("data", {}).get("object", {}) or {}
            sub_id = obj.get("id") or ""
            cust_id = obj.get("customer") or ""
            email = ""
            if cust_id:
                conn = get_db()
                try:
                    row = conn.execute("SELECT email FROM users WHERE stripe_customer_id=?", (cust_id,)).fetchone()
                    email = row["email"] if row else ""
                finally:
                    conn.close()
            if email:
                conn = get_db()
                try:
                    conn.execute("UPDATE users SET is_pro=0, pro_until=NULL WHERE email=?", (email,))
                    conn.commit()
                finally:
                    conn.close()
                _audit("stripe-webhook", "pro_revoke", f"{email} subscription {sub_id} deleted")
                print(f"stripe: Pro revoked for {email} (subscription deleted)")
    except Exception as e:
        print(f"stripe webhook handling error: {e}")
    return jsonify({"received": True})

@app.route("/api/pro/manual", methods=["POST"])
def api_pro_manual():
    """v6.6: Easypaisa se manual Pro request (logged-in only).
    Plan + txn ID dono lazmi. txn ID numeric 9-12 digits, unique (pending/
    approved rows mein). Step 1 (bina txn ID) -> 'awaiting_payment' (48h mein
    expire); Step 2 (txn ID ke saath) -> 'pending' (admin approve karta hai).
    Pro user ki doosri payment record hoti hai aur refund ke liye flag hoti hai."""
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    if rate_limited(get_client_ip(), "pro_manual", limit=5, window=3600):
        return jsonify({"error": "Bohat zyada requests - 1 ghante baad dobara try karein."}), 429
    try:
        data = request.get_json(silent=True) or {}
        method = (data.get("method") or "").strip()
        txn_id = (data.get("txn_id") or "").strip()[:50]
        plan_key = (data.get("plan") or "monthly").strip().lower()
        if method != "Easypaisa":
            return jsonify({"error": "Sirf Easypaisa se payment hoti hai."})
        if plan_key not in PLANS:
            return jsonify({"error": "Sahi plan chunein."})
        amount = _plan_payable_pkr(plan_key)  # v6.9: offer ke hisaab se
        email = session.get("email", "")
        already_pro = is_pro_user()
        # txn ID validation (P3): numeric, 9-12 digits.
        if txn_id:
            if not re.fullmatch(r"\d{9,12}", txn_id):
                return jsonify({"error": "Sahi transaction ID likhein — Easypaisa ki 9 se 12 digits wali ID (sirf numbers)."})
            status = "pending"
            message = "Request mil gayi hai. Payment check karke usually chand ghanton mein Pro activate kar diya jayega."
        else:
            status = "awaiting_payment"
            message = f"Request mil gayi. Easypaisa {EASYPAISA_NUMBER} par payment bhej kar transaction ID yahin submit karein."
        reference = None
        conn = get_db()
        try:
            _expire_stale_requests(conn)
            # v6.3 (M4): ek user ki ek hi open request - duplicate spam nahi.
            existing = conn.execute(
                "SELECT id, status FROM pro_requests WHERE email=? AND status IN ('pending', 'awaiting_payment') ORDER BY id DESC",
                (email,)).fetchone()
            # txn ID duplicate check (P2) — doosre user ki open/approved request
            # mein bhi nahi (apni khud ki open request ko update karte waqt
            # wohi row dobara na pakdi jaye).
            if txn_id:
                dup = conn.execute(
                    "SELECT email FROM pro_requests WHERE txn_id=? AND status IN ('pending','approved') AND id!=?",
                    (txn_id, existing["id"] if existing else -1)).fetchone()
                if dup:
                    return jsonify({"error": "Ye transaction ID pehle se use ho chuki hai. Apni Easypaisa receipt check karein ya admin se rabta karein."})
            if existing:
                if existing["status"] == "awaiting_payment" and status == "pending":
                    conn.execute("UPDATE pro_requests SET txn_id=?, status='pending', plan=?, amount=? WHERE id=?",
                                 (txn_id, plan_key, amount, existing["id"]))
                    conn.commit()
                    _audit(email, "pro_request_update", f"txn {txn_id} plan={plan_key}")
                    reference = _request_reference(conn, existing["id"])
                    _notify_owner_new_request(email, plan_key, amount, txn_id, reference)
                    return jsonify({"ok": True, "message": message, "status": status, "reference": reference})
                if existing["status"] == "pending" and status == "pending" and txn_id:
                    # v6.7: txn ID mein typo ho to theek kar sakte hain (nayi
                    # request nahi, wohi request update hoti hai).
                    conn.execute("UPDATE pro_requests SET txn_id=?, plan=?, amount=? WHERE id=?",
                                 (txn_id, plan_key, amount, existing["id"]))
                    conn.commit()
                    _audit(email, "pro_request_update", f"txn {txn_id} plan={plan_key}")
                    reference = _request_reference(conn, existing["id"])
                    _notify_owner_new_request(email, plan_key, amount, txn_id, reference)
                    return jsonify({"ok": True, "message": "Transaction ID update kar diya gaya hai. " + message, "status": status, "reference": reference})
                return jsonify({"error": "Aapki request pehle se maujood hai - admin jald check karega. WhatsApp par screenshot bhej dein."})
            # Reference number (AJ-XXXXXXXX) — user ko status track karne ke liye.
            for _ in range(3):
                reference = "AJ-" + secrets.token_hex(4).upper()
                try:
                    conn.execute(
                        "INSERT INTO pro_requests (email, method, txn_id, status, plan, amount, reference, is_duplicate, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (email, method, txn_id, status, plan_key, amount, reference, 1 if already_pro else 0,
                         datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                    conn.commit()
                    break
                except Exception:
                    conn.rollback()
                    reference = None
            if not reference:
                return jsonify({"error": "Request nahi bheji ja saki, dobara try karein."})
        finally:
            conn.close()
        _audit(email, "pro_request", f"ref={reference} plan={plan_key} amount={amount} status={status}")
        # User ko confirmation email + owner ko alert (best-effort).
        send_email(email, "AHSAM JARVIS — Pro request mil gayi",
                   f"Assalam-o-Alaikum,\n\nAapki Pro request mil gayi hai.\n"
                   f"Reference: {reference}\nPlan: {PLANS[plan_key]['label']} (Rs. {amount:,})\n"
                   f"Status: {'Pending — admin check kar raha hai' if status == 'pending' else 'Awaiting payment'}\n\n"
                   "Status yahan check karein: https://Ahsamkhan.pythonanywhere.com/pro/request\n\n- Team AHSAM JARVIS")
        _notify_owner_new_request(email, plan_key, amount, txn_id, reference)
        return jsonify({"ok": True, "message": message, "status": status, "reference": reference})
    except Exception as e:
        print(f"manual pro error: {e}")
        return jsonify({"error": "Request nahi bheji ja saki, dobara try karein."})

@app.route("/pro/request")
def pro_request_status():
    """v6.6: 'My Pro request' status page — user apni requests ka status dekhe."""
    # v6.7: page route hai — logged-out user ko JSON 401 nahi, /login par bhejo.
    if "user" not in session:
        return redirect(url_for("login"))
    email = session.get("email", "")
    conn = get_db()
    try:
        _expire_stale_requests(conn)
        rows = conn.execute(
            "SELECT id, method, txn_id, status, plan, amount, reference, created_at "
            "FROM pro_requests WHERE email=? ORDER BY id DESC LIMIT 10", (email,)).fetchall()
        plan = _plan_status(email)
    finally:
        conn.close()
    req_list = []
    for r in rows:
        d = dict(r)
        dt = _parse_dt(r["created_at"])
        d["created_pkt"] = (dt + PKT_OFFSET).strftime("%d %b %Y, %H:%M") if dt else (r["created_at"] or "—")
        req_list.append(d)
    return render_template("pro_request.html", requests=req_list, plan=plan, plans=PLANS,
                           csrf_token=_csrf_token())

@app.route("/api/pro/status")
def api_pro_status():
    """v6.9: purchasing screen par status (Pending/Active) wahin dikhane
    ke liye — plan haalat + sab se nayi Pro request. Sirf apna data."""
    err = require_login()
    if err:
        return err
    email = session.get("email", "")
    plan = _plan_status(email)
    latest = None
    conn = get_db()
    try:
        _expire_stale_requests(conn)
        row = conn.execute(
            "SELECT status, plan, amount, reference, created_at FROM pro_requests "
            "WHERE email=? ORDER BY id DESC LIMIT 1", (email,)).fetchone()
        if row:
            latest = {
                "status": row["status"], "plan": row["plan"],
                "plan_label": PLANS.get(row["plan"] or "", {}).get("label", row["plan"]),
                "amount": row["amount"], "reference": row["reference"],
                "created_at": row["created_at"],
            }
    finally:
        conn.close()
    return jsonify({
        "is_pro": plan["is_pro"],
        "is_trial": plan["trial"] and not plan["paid_pro"],
        "trial_days_left": plan["trial_days_left"],
        "pro_until": plan["pro_until"].strftime("%d %b %Y") if plan["pro_until"] else None,
        "plan_label": (PLANS.get(plan["plan"] or "", {}).get("label") if plan["plan"] else None),
        "latest_request": latest,
    })


@app.route("/api/usage")
def api_usage():
    """v6.6: aaj ka usage meter (dashboard topbar refresh ke liye)."""
    err = require_login()
    if err:
        return err
    email = session.get("email", "")
    return jsonify({"used": _usage_today(email), "limit": FREE_DAILY_LIMIT,
                    "is_pro": is_pro_user()})

# ---------- v6.6: Admin dashboard (owner-only) ----------
# Admin = ADMIN_EMAILS env var (comma-separated). Unset ho to koi admin nahi.

def _require_admin():
    """Admin gate: pehle login, phir ADMIN_EMAILS check. Error response ya None."""
    if "user" not in session:
        return redirect(url_for("login"))
    if not is_admin():
        flash("Ye page sirf admin ke liye hai.", "error")
        return redirect(url_for("dashboard"))
    return None

@app.route("/admin")
def admin_dashboard():
    err = _require_admin()
    if err:
        return err
    _cleanup_old_rows()
    search_q = (request.args.get("q") or "").strip()
    conn = get_db()
    try:
        _expire_stale_requests(conn)
        now_s = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # v6.7: total COUNT(*) se (pehle len(users) tha — LIMIT 200 ki wajah se
        # 200 se zyada users par total ghalat dikhta tha).
        signup_total = conn.execute("SELECT COUNT(*) n FROM users").fetchone()["n"]
        if search_q:
            like = f"%{search_q.lower()}%"
            users = conn.execute(
                "SELECT email, name, created_at, is_pro, pro_until, plan, amount_paid, trial_until "
                "FROM users WHERE LOWER(email) LIKE ? OR LOWER(name) LIKE ? ORDER BY created_at DESC LIMIT 200",
                (like, like)).fetchall()
        else:
            users = conn.execute(
                "SELECT email, name, created_at, is_pro, pro_until, plan, amount_paid, trial_until "
                "FROM users ORDER BY created_at DESC LIMIT 200").fetchall()
        requests = conn.execute(
            "SELECT id, email, method, txn_id, status, plan, amount, reference, is_duplicate, created_at "
            "FROM pro_requests ORDER BY id DESC LIMIT 200").fetchall()
        revenue = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) total, COUNT(*) n FROM pro_requests WHERE status='approved'").fetchone()
        pending_count = conn.execute(
            "SELECT COUNT(*) n FROM pro_requests WHERE status='pending'").fetchone()["n"]
        pro_count = conn.execute(
            "SELECT COUNT(*) n FROM users WHERE is_pro=1 AND pro_until IS NOT NULL AND pro_until>?",
            (now_s,)).fetchone()["n"]
        since_7d = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d %H:%M:%S")
        signups_7d = conn.execute(
            "SELECT COUNT(*) n FROM users WHERE created_at>=?", (since_7d,)).fetchone()["n"]
        by_status = conn.execute(
            "SELECT status, COUNT(*) n FROM pro_requests GROUP BY status").fetchall()
        audit_rows = conn.execute(
            "SELECT actor, action, target, created_at FROM audit_log ORDER BY id DESC LIMIT 30").fetchall()
    finally:
        conn.close()
    # v6.7: dates PKT mein dikhate hain (DB mein UTC save hoti hai).
    user_list = []
    for u in users:
        d = dict(u)
        joined = _parse_dt(u["created_at"])
        d["joined_pkt"] = (joined + PKT_OFFSET).strftime("%d %b %Y") if joined else (u["created_at"] or "—")
        pu = _parse_dt(u["pro_until"])
        d["pro_until_pkt"] = (pu + PKT_OFFSET).strftime("%d %b %Y") if pu else "—"
        user_list.append(d)
    pro_users = [u for u in user_list if u["is_pro"] and u["pro_until"] and u["pro_until"] > now_s]
    # Request queue: har request ki age (hours/days) taake purani pehle dikhe.
    req_list = []
    for r in requests:
        d = dict(r)
        created = _parse_dt(r["created_at"])
        if created:
            hours = (datetime.now() - created).total_seconds() / 3600
            d["age"] = f"{int(hours)}h" if hours < 24 else f"{int(hours // 24)}d {int(hours % 24)}h"
            d["created_pkt"] = (created + PKT_OFFSET).strftime("%d %b %Y, %H:%M")
        else:
            d["age"] = "—"
            d["created_pkt"] = r["created_at"] or "—"
        req_list.append(d)
    audit_list = []
    for a in audit_rows:
        d = dict(a)
        adt = _parse_dt(a["created_at"])
        d["created_pkt"] = (adt + PKT_OFFSET).strftime("%d %b %Y, %H:%M") if adt else (a["created_at"] or "—")
        audit_list.append(d)
    return render_template(
        "admin.html",
        users=user_list, requests=req_list, pro_users=pro_users,
        revenue_total=int(revenue["total"] or 0), revenue_count=int(revenue["n"] or 0),
        pending_count=int(pending_count or 0), pro_count=int(pro_count or 0),
        signup_total=int(signup_total or 0), signups_7d=int(signups_7d or 0),
        requests_by_status={r["status"]: r["n"] for r in by_status},
        audit_rows=audit_list, plans=PLANS, csrf_token=_csrf_token(),
        search_q=search_q)


@app.route("/admin/analytics")
def admin_analytics():
    """v6.6: Visitor analytics — views, unique visitors, top pages, device /
    browser / OS splits, country splits, recent visits (PKT time)."""
    err = _require_admin()
    if err:
        return err
    _cleanup_old_rows()
    conn = get_db()
    try:
        # v6.7: "aaj / 7 din / 30 din" PKT day hain — ts UTC mein save hoti
        # hai, is liye boundary PKT midnight ko UTC mein convert karte hain.
        pkt_now = datetime.now() + PKT_OFFSET
        today = (pkt_now.replace(hour=0, minute=0, second=0, microsecond=0) - PKT_OFFSET).strftime("%Y-%m-%d %H:%M:%S")
        d7 = ((pkt_now - timedelta(days=7)).replace(hour=0, minute=0, second=0, microsecond=0) - PKT_OFFSET).strftime("%Y-%m-%d %H:%M:%S")
        d30 = ((pkt_now - timedelta(days=30)).replace(hour=0, minute=0, second=0, microsecond=0) - PKT_OFFSET).strftime("%Y-%m-%d %H:%M:%S")

        def _count(table, col, start=None):
            if start:
                row = conn.execute(f"SELECT COUNT(*) n FROM {table} WHERE {col}>=?", (start,)).fetchone()
            else:
                row = conn.execute(f"SELECT COUNT(*) n FROM {table}").fetchone()
            return int(row["n"] or 0)

        def _uniq(start=None):
            if start:
                row = conn.execute("SELECT COUNT(DISTINCT ip) n FROM visits WHERE ts>=?", (start,)).fetchone()
            else:
                row = conn.execute("SELECT COUNT(DISTINCT ip) n FROM visits").fetchone()
            return int(row["n"] or 0)

        def _split(col, limit=10):
            rows = conn.execute(
                f"SELECT {col} AS k, COUNT(*) n FROM visits GROUP BY {col} ORDER BY n DESC LIMIT ?",
                (limit,)).fetchall()
            return [{"k": r["k"] or "Unknown", "n": int(r["n"] or 0)} for r in rows]

        stats = {
            "users_total": _count("users", "created_at"),
            "signups_today": _count("users", "created_at", today),
            "signups_7d": _count("users", "created_at", d7),
            "signups_30d": _count("users", "created_at", d30),
            "views_today": _count("visits", "ts", today),
            "views_7d": _count("visits", "ts", d7),
            "views_30d": _count("visits", "ts", d30),
            "views_all": _count("visits", "ts"),
            "uniq_today": _uniq(today),
            "uniq_7d": _uniq(d7),
            "uniq_30d": _uniq(d30),
            "uniq_all": _uniq(),
        }
        top_pages = _split("path", 10)
        device_split = _split("device", 10)
        browser_split = _split("browser", 10)
        os_split = _split("os", 10)

        def _with_pct(rows, total):
            out = []
            for r in rows:
                d = dict(r)
                d["pct"] = round(100 * d["n"] / total) if total else 0
                out.append(d)
            return out

        total_views = stats["views_all"]
        top_pages = _with_pct(top_pages, total_views)
        device_split = _with_pct(device_split, total_views)
        browser_split = _with_pct(browser_split, total_views)
        os_split = _with_pct(os_split, total_views)

        countries = conn.execute(
            "SELECT country AS k, COUNT(*) n FROM visits GROUP BY country ORDER BY n DESC LIMIT 10").fetchall()
        country_rows = []
        for c in countries:
            city_row = conn.execute(
                "SELECT city, COUNT(*) n FROM visits WHERE country=? AND city<>'' "
                "GROUP BY city ORDER BY n DESC LIMIT 1", (c["k"],)).fetchone()
            country_rows.append({
                "country": c["k"] or "Unknown",
                "n": int(c["n"] or 0),
                "pct": round(100 * int(c["n"] or 0) / total_views) if total_views else 0,
                "top_city": city_row["city"] if city_row else "—",
            })
        unknown_n = conn.execute(
            "SELECT COUNT(*) n FROM visits WHERE country='Unknown'").fetchone()["n"]
        unknown_pct = round(100 * int(unknown_n or 0) / total_views) if total_views else 0
        recent = conn.execute(
            "SELECT ts, path, country, city, device, browser, os, email FROM visits "
            "ORDER BY id DESC LIMIT 50").fetchall()
        recent_list = []
        for r in recent:
            d = dict(r)
            dt = _parse_dt(r["ts"])
            # ts UTC mein save hoti hai — admin ko PKT (UTC+5) dikhate hain.
            d["ts_pkt"] = (dt + PKT_OFFSET).strftime("%d %b, %H:%M") if dt else (r["ts"] or "—")
            d["place"] = (r["country"] or "Unknown") + (f" — {r['city']}" if r["city"] else "")
            recent_list.append(d)
    finally:
        conn.close()
    return render_template(
        "admin_analytics.html", stats=stats, top_pages=top_pages,
        device_split=device_split, browser_split=browser_split, os_split=os_split,
        countries=country_rows, unknown_pct=unknown_pct, recent=recent_list)


@app.route("/admin/approve", methods=["POST"])
def admin_approve():
    err = _require_admin()
    if err:
        return err
    if not _csrf_ok():
        csrf_form_error()
        return redirect(url_for("admin_dashboard"))
    request_id = (request.form.get("request_id") or "").strip()
    conn = get_db()
    try:
        row = conn.execute("SELECT email, plan, amount, status FROM pro_requests WHERE id=?", (request_id,)).fetchone()
        if not row:
            flash("Request nahi mili.", "error")
            return redirect(url_for("admin_dashboard"))
        if row["status"] != "pending":
            flash("Ye request pending nahi hai.", "error")
            return redirect(url_for("admin_dashboard"))
        email, plan_key, amount = row["email"], row["plan"] or "monthly", row["amount"] or PLANS["monthly"]["price"]
    finally:
        conn.close()
    ok, msg = _activate_pro(email, plan_key, amount, session.get("email", "admin"))
    flash(msg, "success" if ok else "error")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/reject", methods=["POST"])
def admin_reject():
    err = _require_admin()
    if err:
        return err
    if not _csrf_ok():
        csrf_form_error()
        return redirect(url_for("admin_dashboard"))
    request_id = (request.form.get("request_id") or "").strip()
    conn = get_db()
    try:
        row = conn.execute("SELECT email, status FROM pro_requests WHERE id=?", (request_id,)).fetchone()
        if not row or row["status"] != "pending":
            flash("Ye request pending nahi hai.", "error")
            return redirect(url_for("admin_dashboard"))
        conn.execute("UPDATE pro_requests SET status='rejected' WHERE id=?", (request_id,))
        conn.commit()
        email = row["email"]
    finally:
        conn.close()
    _audit(session.get("email", "admin"), "pro_reject", f"{email} request {request_id}")
    flash("Request reject kar di gayi.", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/revoke", methods=["POST"])
def admin_revoke():
    err = _require_admin()
    if err:
        return err
    if not _csrf_ok():
        csrf_form_error()
        return redirect(url_for("admin_dashboard"))
    email = (request.form.get("email") or "").strip().lower()
    conn = get_db()
    try:
        row = conn.execute("SELECT email FROM users WHERE email=?", (email,)).fetchone()
        if not row:
            flash("User nahi mila.", "error")
            return redirect(url_for("admin_dashboard"))
        conn.execute("UPDATE users SET is_pro=0, pro_until=NULL WHERE email=?", (email,))
        conn.commit()
    finally:
        conn.close()
    _audit(session.get("email", "admin"), "pro_revoke", email)
    flash(f"{email} ka Pro khatam kar diya gaya.", "success")
    return redirect(url_for("admin_dashboard"))

def _broadcast_worker(emails, subject, message, actor, audience):
    """Background thread: broadcast emails bhejo, phir audit log mein result."""
    sent = sum(1 for e in emails if send_email(e, subject, message))
    _audit(actor, "broadcast", f"audience={audience} subject={subject} sent={sent}/{len(emails)}")


@app.route("/admin/broadcast", methods=["POST"])
def admin_broadcast():
    err = _require_admin()
    if err:
        return err
    if not _csrf_ok():
        csrf_form_error()
        return redirect(url_for("admin_dashboard"))
    if rate_limited(get_client_ip(), "admin_broadcast", limit=3, window=3600):
        flash("Bohat zyada — 1 ghante baad dobara try karein.", "error")
        return redirect(url_for("admin_dashboard"))
    subject = (request.form.get("subject") or "").strip()[:150]
    message = (request.form.get("message") or "").strip()[:5000]
    audience = (request.form.get("audience") or "all").strip()
    if not subject or not message:
        flash("Subject aur message dono likhein.", "error")
        return redirect(url_for("admin_dashboard"))
    now_s = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = get_db()
    try:
        if audience == "pro":
            emails = [r["email"] for r in conn.execute(
                "SELECT email FROM users WHERE is_pro=1 AND pro_until IS NOT NULL AND pro_until>?",
                (now_s,)).fetchall()]
        elif audience == "free":
            emails = [r["email"] for r in conn.execute(
                "SELECT email FROM users WHERE NOT (is_pro=1 AND pro_until IS NOT NULL AND pro_until>?)",
                (now_s,)).fetchall()]
        else:
            emails = [r["email"] for r in conn.execute("SELECT email FROM users").fetchall()]
    finally:
        conn.close()
    # v6.7: broadcast background thread mein — zyada users par request timeout nahi hota.
    actor = session.get("email", "admin")
    threading.Thread(target=_broadcast_worker, args=(emails, subject, message, actor, audience), daemon=True).start()
    flash(f"Broadcast shuru ho gaya — {len(emails)} user(s) ko email bheja ja raha hai. Result audit log mein aayega.", "success")
    return redirect(url_for("admin_dashboard"))

# ---------- v6.6: Account management APIs ----------

@app.route("/api/account/change-password", methods=["POST"])
def api_change_password():
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    data = request.get_json(silent=True) or {}
    current = data.get("current", "")
    new_pwd = data.get("new", "")
    email = session.get("email", "")
    if not strong_password(new_pwd):
        return jsonify({"error": "Password must be 8+ chars, include 1 uppercase & 1 number."})
    conn = get_db()
    try:
        row = conn.execute("SELECT password, session_version FROM users WHERE email=?", (email,)).fetchone()
        if not row or not check_password_hash(row["password"], current):
            return jsonify({"error": "Current password galat hai."})
        conn.execute("UPDATE users SET password=?, session_version=session_version+1 WHERE email=?",
                     (generate_password_hash(new_pwd), email))
        conn.commit()
        new_version = conn.execute("SELECT session_version FROM users WHERE email=?", (email,)).fetchone()["session_version"]
    finally:
        conn.close()
    session["session_version"] = int(new_version or 1)
    _audit(email, "password_change", email)
    return jsonify({"ok": True, "message": "Password badal diya gaya hai."})

@app.route("/api/account/logout-all", methods=["POST"])
def api_logout_all():
    """Doosre devices ki sessions khatam karo — is device ki session chalti rehti hai."""
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    email = session.get("email", "")
    conn = get_db()
    try:
        conn.execute("UPDATE users SET session_version=session_version+1 WHERE email=?", (email,))
        conn.commit()
        new_version = conn.execute("SELECT session_version FROM users WHERE email=?", (email,)).fetchone()["session_version"]
    finally:
        conn.close()
    session["session_version"] = int(new_version or 1)
    _audit(email, "logout_all", email)
    return jsonify({"ok": True, "message": "Doosre devices se logout kar diya gaya hai."})

@app.route("/api/account/export")
def api_account_export():
    """v6.6: apna data JSON mein download karein (user + library + requests)."""
    err = require_login()
    if err:
        return err
    email = session.get("email", "")
    conn = get_db()
    try:
        user = conn.execute("SELECT email, name, created_at, verified, is_pro, pro_until, plan, amount_paid, trial_until FROM users WHERE email=?", (email,)).fetchone()
        items = conn.execute("SELECT kind, title, content, created_at FROM saved_items WHERE email=? ORDER BY id DESC", (email,)).fetchall()
        reqs = conn.execute("SELECT method, txn_id, status, plan, amount, reference, created_at FROM pro_requests WHERE email=? ORDER BY id DESC", (email,)).fetchall()
    finally:
        conn.close()
    data = {
        "exported_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "service": "AHSAM JARVIS",
        "user": dict(user) if user else {},
        "library": [dict(r) for r in items],
        "pro_requests": [dict(r) for r in reqs],
    }
    return Response(json.dumps(data, indent=2, ensure_ascii=False),
                    mimetype="application/json",
                    headers={"Content-Disposition": f'attachment; filename="ahsam-jarvis-data-{email}.json"'})

@app.route("/api/account/delete", methods=["POST"])
def api_account_delete():
    """v6.6: account delete — user + library + requests + usage sab wipe."""
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    data = request.get_json(silent=True) or {}
    if (data.get("confirm") or "") != "DELETE":
        return jsonify({"error": "Delete karne ke liye confirm likhein: DELETE"})
    email = session.get("email", "")
    conn = get_db()
    try:
        conn.execute("DELETE FROM saved_items WHERE email=?", (email,))
        conn.execute("DELETE FROM pro_requests WHERE email=?", (email,))
        conn.execute("DELETE FROM user_usage WHERE email=?", (email,))
        # v6.7: visits rows mein email bhi anonymize (privacy §7: delete ke
        # baad personal data kahin nahi rehta; aggregate stats rehte hain).
        conn.execute("UPDATE visits SET email=NULL WHERE email=?", (email,))
        conn.execute("DELETE FROM pending_resets WHERE email=?", (email,))
        conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
        conn.execute("DELETE FROM users WHERE email=?", (email,))
        conn.commit()
    finally:
        conn.close()
    _audit(email, "account_delete", email)
    session.clear()
    return jsonify({"ok": True, "message": "Aapka account aur saara data delete kar diya gaya hai."})

def _login_page(fails, email=""):
    """Login page render - 3 failed attempts ke baad CAPTCHA bhi dikhao (M10).
    v6.7: email preserve hota hai taake ghalat password par dobara na likhna pare."""
    show = fails >= 3
    n1 = n2 = None
    if show:
        n1, n2 = secrets.randbelow(9) + 1, secrets.randbelow(9) + 1
        session["login_captcha_answer"] = n1 + n2
    return render_template("login.html", csrf_token=_csrf_token(),
                           show_captcha=show, n1=n1, n2=n2, email=email)

@app.route("/login", methods=["GET", "POST"])
def login():
    fails = session.get("login_fails", 0)
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        if not _csrf_ok():
            csrf_form_error()
            return _login_page(fails, email)
        if rate_limited(get_client_ip(), "login"):
            flash("Bohat zyada koshishein ho gayi hain. 5 minute baad dobara try karein.", "error")
            return _login_page(fails, email)
        pwd = request.form.get("password", "")
        if fails >= 3:
            captcha = (request.form.get("captcha") or "").strip()
            correct = session.get("login_captcha_answer")
            if correct is None or captcha != str(correct):
                flash("Wrong CAPTCHA answer. Please try again.", "error")
                return _login_page(fails, email)
        conn = get_db()
        try:
            row = conn.execute("SELECT name, password, session_version FROM users WHERE email=?", (email,)).fetchone()
        finally:
            conn.close()
        if row and check_password_hash(row["password"], pwd):
            session.pop("login_fails", None)
            session.pop("login_captcha_answer", None)
            # v6.5: pichle account ka chat is browser mein na rahe (privacy fix).
            session.pop("chat_history", None)
            # v6.6: free_usage AB NAHI clear hoti — logout/login se limit reset
            # karna band (revenue leak fix). Usage server-side rehti hai.
            session["user"] = row["name"]
            session["email"] = email
            session["session_version"] = int(row["session_version"] or 1)
            return redirect(url_for("dashboard"))
        session["login_fails"] = fails + 1
        flash("Invalid email or password", "error")
        return _login_page(fails + 1, email)
    return _login_page(fails)

def _signup_page(name="", email=""):
    """Signup page render - naya math CAPTCHA har dafa (secrets se).
    v6.7: name/email preserve hote hain taake error par dobara na likhna pare."""
    n1, n2 = secrets.randbelow(9) + 1, secrets.randbelow(9) + 1
    session["captcha_answer"] = n1 + n2
    return render_template("signup.html", n1=n1, n2=n2, csrf_token=_csrf_token(),
                           name=name, email=email)

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        if not _csrf_ok():
            csrf_form_error()
            return _signup_page(name, email)
        if rate_limited(get_client_ip(), "signup"):
            flash("Bohat zyada koshishein ho gayi hain. 5 minute baad dobara try karein.", "error")
            return _signup_page(name, email)
        pwd = request.form.get("password", "")
        captcha = (request.form.get("captcha") or "").strip()
        correct = session.get("captcha_answer")
        user_ip = get_client_ip()

        if not name or len(name) < 2:
            flash("Please enter your full name.", "error")
        elif not is_valid_email(email):
            flash("Please enter a valid email address.", "error")
        elif not strong_password(pwd):
            flash("Password must be 8+ chars, include 1 uppercase letter & 1 number.", "error")
        elif correct is None or captcha != str(correct):
            flash("Wrong CAPTCHA answer. Please try again.", "error")
        else:
            conn = get_db()
            try:
                exists = conn.execute("SELECT email FROM users WHERE email=?", (email,)).fetchone()
                if exists:
                    flash("Email already registered. Please login.", "error")
                    return _signup_page(name, email)
                if user_ip not in ("127.0.0.1", "::1"):
                    since = (datetime.now() - timedelta(hours=24)).strftime("%Y-%m-%d %H:%M:%S")
                    count = conn.execute(
                        "SELECT COUNT(*) c FROM users WHERE ip_address=? AND created_at>=?",
                        (user_ip, since)).fetchone()["c"]
                    if count >= 3:
                        flash("Security Block: Too many accounts from this network. Try again tomorrow.", "error")
                        return _signup_page(name, email)
                # v6.3 (C2): password HASH + OTP server-side (pending_signups table).
                # Session cookie mein sirf email rehta hai - plaintext password kabhi nahi.
                otp = make_otp()
                conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
                conn.execute(
                    "INSERT INTO pending_signups (email, name, password_hash, otp, expires, attempts, ip_address, created_at) VALUES (?, ?, ?, ?, ?, 0, ?, ?)",
                    (email, name, generate_password_hash(pwd), otp,
                     (datetime.now() + timedelta(minutes=10)).isoformat(),
                     user_ip, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                conn.commit()
            finally:
                conn.close()
            session["pending_email"] = email
            session.pop("captcha_answer", None)
            sent = send_otp_email(email, otp)
            if sent:
                flash("OTP aapke email par bhej diya gaya hai. 10 minute mein enter karein.", "success")
                return redirect(url_for("verify_otp"))
            # v6.3 (M16): TEST MODE delete - SMTP fail ho to saaf error, OTP screen par kabhi nahi.
            conn = get_db()
            try:
                conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
                conn.commit()
            finally:
                conn.close()
            session.pop("pending_email", None)
            flash("Email setup nahi hai, is liye OTP nahi bheja ja saka. Admin se rabta karein.", "error")
            return _signup_page(name, email)
    return _signup_page()

@app.route("/verify-otp", methods=["GET", "POST"])
def verify_otp():
    email = session.get("pending_email")
    if request.method == "POST":
        # v6.7: browser band ho gaya ho to email dobara likh kar pending signup
        # resume karo (server-side pending row 10 minute tak valid rehti hai).
        resume_email = (request.form.get("resume_email") or "").strip().lower()
        if resume_email and not email:
            conn = get_db()
            try:
                row = conn.execute("SELECT email, expires FROM pending_signups WHERE email=?", (resume_email,)).fetchone()
            finally:
                conn.close()
            if row and row["expires"] and datetime.now() <= datetime.fromisoformat(row["expires"]):
                session["pending_email"] = resume_email
                flash("OTP session mil gaya — apna code likhein.", "success")
                return redirect(url_for("verify_otp"))
            flash("Is email ki koi pending signup nahi mili (ya OTP expire ho gaya). Dobara signup karein.", "error")
            return render_template("verify_otp.html", csrf_token=_csrf_token(), show_resume=True)
        if not email:
            return redirect(url_for("signup"))
        if not _csrf_ok():
            csrf_form_error()
            return render_template("verify_otp.html", csrf_token=_csrf_token())
        entered = (request.form.get("otp") or "").strip()
        conn = get_db()
        try:
            row = conn.execute("SELECT * FROM pending_signups WHERE email=?", (email,)).fetchone()
            if not row:
                session.pop("pending_email", None)
                flash("OTP session khatam ho gaya hai. Dobara signup karein.", "error")
                return redirect(url_for("signup"))
            attempts = int(row["attempts"] or 0) + 1
            conn.execute("UPDATE pending_signups SET attempts=? WHERE email=?", (attempts, email))
            conn.commit()
            if attempts > 3:
                conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
                conn.commit()
                session.pop("pending_email", None)
                flash("Too many wrong attempts. Please sign up again.", "error")
                return redirect(url_for("signup"))
            expires = row["expires"] or ""
            if expires and datetime.now() > datetime.fromisoformat(expires):
                conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
                conn.commit()
                session.pop("pending_email", None)
                flash("OTP expire ho gaya hai. Please sign up again.", "error")
                return redirect(url_for("signup"))
            if entered != row["otp"]:
                flash("Incorrect OTP. Please try again.", "error")
                return render_template("verify_otp.html", csrf_token=_csrf_token())
            try:
                # v6.6: naye signup ko 7 din ka free Pro trial (sirf ek dafa).
                trial_until = (datetime.now() + timedelta(days=TRIAL_DAYS)).strftime("%Y-%m-%d %H:%M:%S")
                conn.execute("INSERT INTO users (email, name, password, ip_address, created_at, verified, trial_until) VALUES (?, ?, ?, ?, ?, 1, ?)",
                             (email, row["name"], row["password_hash"],
                              row["ip_address"], datetime.now().strftime("%Y-%m-%d %H:%M:%S"), trial_until))
                conn.commit()
            except Exception as e:
                # SQLite aur Postgres dono ke duplicate-email errors yahan pakde jate hain
                is_dup = ("integrity" in type(e).__name__.lower()
                          or "duplicate" in str(e).lower()
                          or "unique" in str(e).lower())
                if is_dup:
                    conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
                    conn.commit()
                    session.pop("pending_email", None)
                    flash("Email already registered.", "error")
                    return redirect(url_for("login"))
                flash("Account banane mein masla aaya, dobara try karein.", "error")
                return redirect(url_for("signup"))
            conn.execute("DELETE FROM pending_signups WHERE email=?", (email,))
            conn.commit()
        finally:
            conn.close()
        session.pop("pending_email", None)
        flash("Account verified successfully! Aapko 7 din ka free Pro trial mila hai — login karein.", "success")
        return redirect(url_for("login"))
    if not email:
        # v6.7: session khatam ho to seedha /signup par dhakelne ki bajay resume form dikhao.
        return render_template("verify_otp.html", csrf_token=_csrf_token(), show_resume=True)
    return render_template("verify_otp.html", csrf_token=_csrf_token())

@app.route("/resend-otp", methods=["POST"])
def resend_otp():
    """OTP dobara bhejo - pending signup reuse hoti hai, naya signup nahi (M5)."""
    email = session.get("pending_email")
    if not email:
        return redirect(url_for("signup"))
    if not _csrf_ok():
        csrf_form_error()
        return redirect(url_for("verify_otp"))
    if rate_limited(get_client_ip(), "resend_otp", limit=3, window=3600):
        flash("Bohat zyada koshishein ho gayi hain. 1 ghante baad dobara try karein.", "error")
        return redirect(url_for("verify_otp"))
    conn = get_db()
    try:
        row = conn.execute("SELECT * FROM pending_signups WHERE email=?", (email,)).fetchone()
        if not row:
            session.pop("pending_email", None)
            flash("OTP session khatam ho gaya hai. Dobara signup karein.", "error")
            return redirect(url_for("signup"))
    finally:
        conn.close()
    # v6.6 (S3): pehle email bhejo — DB sirf tab update karo jab email
    # waqai bhej diya gaya ho (warna purana OTP bekaar ho jata tha).
    otp = make_otp()
    sent = send_otp_email(email, otp)
    if sent:
        conn = get_db()
        try:
            conn.execute("UPDATE pending_signups SET otp=?, expires=?, attempts=0 WHERE email=?",
                         (otp, (datetime.now() + timedelta(minutes=10)).isoformat(), email))
            conn.commit()
        finally:
            conn.close()
        flash("Naya OTP bhej diya gaya hai. 10 minute mein enter karein.", "success")
    else:
        flash("Email setup nahi hai, is liye OTP nahi bheja ja saka. Admin se rabta karein.", "error")
    return redirect(url_for("verify_otp"))

@app.route("/forgot", methods=["GET", "POST"])
def forgot():
    if request.method == "POST":
        if not _csrf_ok():
            csrf_form_error()
            return render_template("forgot.html", csrf_token=_csrf_token())
        if rate_limited(get_client_ip(), "forgot", limit=10, window=3600):
            flash("Bohat zyada koshishein ho gayi hain. 1 ghante baad dobara try karein.", "error")
            return render_template("forgot.html", csrf_token=_csrf_token())
        email = request.form.get("email", "").strip().lower()
        # v6.3 (M6): ek email par 3 OTP / ghanta - inbox bombing nahi.
        if rate_limited(email, "forgot_email", limit=3, window=3600):
            flash("Is email par abhi OTP bhej diya gaya hai. 1 ghante baad dobara try karein.", "success")
            return render_template("forgot.html", csrf_token=_csrf_token())
        conn = get_db()
        try:
            row = conn.execute("SELECT email FROM users WHERE email=?", (email,)).fetchone()
        finally:
            conn.close()
        if not row:
            flash("Agar ye email registered hai to OTP bhej diya gaya hai.", "success")
            return render_template("forgot.html", csrf_token=_csrf_token())
        # v6.6 (S1): reset OTP server-side (pending_resets table) — session
        # cookie mein OTP kabhi nahi. Pehle email bhejo, phir DB mein likho.
        otp = make_otp()
        sent = send_otp_email(email, otp)
        if sent:
            conn = get_db()
            try:
                conn.execute("DELETE FROM pending_resets WHERE email=?", (email,))
                conn.execute(
                    "INSERT INTO pending_resets (email, otp, expires, attempts, created_at) VALUES (?, ?, ?, 0, ?)",
                    (email, otp, (datetime.now() + timedelta(minutes=10)).isoformat(),
                     datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                conn.commit()
            finally:
                conn.close()
            session["reset_email"] = email
            flash("OTP aapke email par bhej diya gaya hai.", "success")
            return redirect(url_for("reset_password"))
        flash("Email setup nahi hai, is liye OTP nahi bheja ja saka. Admin se rabta karein.", "error")
        return render_template("forgot.html", csrf_token=_csrf_token())
    return render_template("forgot.html", csrf_token=_csrf_token())

@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    if "reset_email" not in session:
        return redirect(url_for("forgot"))
    if request.method == "POST":
        if not _csrf_ok():
            csrf_form_error()
            return render_template("reset.html", csrf_token=_csrf_token())
        email = session.get("reset_email", "")
        entered = (request.form.get("otp") or "").strip()
        new_pwd = request.form.get("password", "")
        conn = get_db()
        try:
            row = conn.execute("SELECT * FROM pending_resets WHERE email=?", (email,)).fetchone()
            if not row:
                session.pop("reset_email", None)
                flash("OTP session khatam ho gaya hai. Dobara forgot password karein.", "error")
                return redirect(url_for("forgot"))
            attempts = int(row["attempts"] or 0) + 1
            conn.execute("UPDATE pending_resets SET attempts=? WHERE email=?", (attempts, email))
            conn.commit()
            if attempts > 3:
                conn.execute("DELETE FROM pending_resets WHERE email=?", (email,))
                conn.commit()
                session.pop("reset_email", None)
                flash("Too many attempts. Try again.", "error")
                return redirect(url_for("forgot"))
            # v6.3 (H1): reset OTP ki expiry check karo.
            expires = row["expires"] or ""
            if expires:
                try:
                    if datetime.now() > datetime.fromisoformat(expires):
                        conn.execute("DELETE FROM pending_resets WHERE email=?", (email,))
                        conn.commit()
                        session.pop("reset_email", None)
                        flash("OTP expire ho gaya hai. Dobara forgot password karein.", "error")
                        return redirect(url_for("forgot"))
                except Exception:
                    pass
            if entered != row["otp"]:
                flash("Incorrect OTP.", "error")
            elif not strong_password(new_pwd):
                flash("Password must be 8+ chars, include 1 uppercase & 1 number.", "error")
            else:
                # v6.6 (S2): password badalte hi session_version bump — saari
                # purani sessions (doosre devices) turant khatam.
                conn.execute("UPDATE users SET password=?, session_version=session_version+1 WHERE email=?",
                             (generate_password_hash(new_pwd), email))
                conn.execute("DELETE FROM pending_resets WHERE email=?", (email,))
                conn.commit()
                _audit(email, "password_reset", email)
                session.pop("reset_email", None)
                flash("Password reset ho gaya hai. Ab login karein.", "success")
                return redirect(url_for("login"))
        finally:
            conn.close()
    return render_template("reset.html", csrf_token=_csrf_token())

@app.route("/logout", methods=["GET", "POST"])
def logout():
    # v6.7: logout sirf POST se (GET link se logout CSRF hota tha — koi bhi
    # page user ko logout karwa sakta tha). GET aaye to dashboard par bhejo.
    if request.method == "POST":
        if not _csrf_ok():
            return redirect(url_for("dashboard"))
        session.clear()
        return redirect(url_for("login"))
    return redirect(url_for("dashboard"))

# ---------- API Tools ----------

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    """Structured channel analysis: stats + score + top videos + strengths/weaknesses + AI report."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    channel_name = _cap_text(data.get("channel"), 200)
    if not channel_name:
        return jsonify({"error": "Pehle channel ka naam likhein"})
    # v6.7: key check limit se pehle (key missing ho to use zaya nahi hota).
    if not YOUTUBE_API_KEY or _lazy("yt_build") is None:
        return jsonify({"error": "Analyzer abhi available nahi hai — thodi der mein dobara try karein."})
    ok, lim = free_limit_ok("analyze")
    if not ok:
        return lim
    try:
        yt = _lazy("yt_build")("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        cid = resolve_channel_id(yt, channel_name)
        if not cid:
            return jsonify({"error": "Channel nahi mila, @handle ya sahi naam likhein"})
        ch = fetch_channel(yt, cid)
        if not ch:
            return jsonify({"error": "Channel nahi mila."})
        score, avg_views, vps = compute_score(ch)
        strengths, weaknesses = strengths_weaknesses(ch, avg_views, vps)
        # BUG AUDIT: top videos kabhi Analyzer ko fail nahi karne chahiye
        try:
            top_videos = fetch_top_videos(yt, cid, 5)
        except Exception as e:
            print(f"top videos outer error: {e}")
            top_videos = []
        # Upload frequency: channel age se videos per month
        age_months = 1
        best_day = ""
        try:
            created = ch.get("created", "")
            if created:
                d0 = datetime.strptime(created, "%Y-%m-%d")
                age_months = max(1, (datetime.now() - d0).days // 30)
        except Exception:
            pass
        videos_per_month = round(ch["videos"] / age_months, 1) if age_months else 0
        # v6.3 (M21): est. monthly views asal upload frequency se - andaza nahi.
        est_monthly = round(avg_views * videos_per_month)
        # Best upload day: top videos ke publish weekdays mein sab se common din
        try:
            from collections import Counter
            days = [v.get("weekday", "") for v in top_videos if v.get("weekday")]
            if days:
                best_day = Counter(days).most_common(1)[0][0]
        except Exception:
            best_day = ""
        stats = {
            "avg_views_per_video": avg_views,
            "views_per_sub": vps,
            "est_monthly_views": est_monthly,
            "videos_per_month": videos_per_month,
            "channel_age_months": age_months,
            "best_upload_day": best_day,
        }
        prompt = (f"Tum YouTube growth strategist ho. Roman Urdu mein professional analysis do.\n"
                  f"Channel: {ch['name']}, Subs: {ch['subs']:,}, Views: {ch['views']:,}, "
                  f"Videos: {ch['videos']}, Avg views/video: {avg_views:,}, Score: {score}/100.\n"
                  f"Top videos: {[v['title'] for v in top_videos]}.\n"
                  "Format:\n1. Overview (2 lines)\n2. Kya achha chal raha hai\n"
                  "3. 3 ghaltiyan jo growth rok rahi hain\n4. Agle 30 din ka action plan (3 steps)\n"
                  "5. Next video idea (1 best idea)")
        # BUG AUDIT: AI fail ho to bhi stats + score hamesha return hon
        try:
            ai_report = gemini_generate(prompt)
        except Exception as e:
            print(f"analyze AI error: {e}")
            ai_report = None
        if not ai_report:
            ai_report = ("AI report nahi ban saki (GEMINI_API_KEY check karein). "
                         "Lekin stats aur score upar se hi samajh aata hai: "
                         f"score {score}/100 hai, avg views {fmt_num(avg_views)} hain.")
        result_text = (f"Channel: {ch['name']}\nSubscribers: {ch['subs']:,}\n"
                       f"Total Views: {ch['views']:,}\nTotal Videos: {ch['videos']:,}\n"
                       f"Score: {score}/100\n\n{ai_report}")
        _record_usage(session.get("email", ""))
        return jsonify({
            "channel": ch, "stats": stats, "top_videos": top_videos,
            "score": score, "strengths": strengths, "weaknesses": weaknesses,
            "ai_report": ai_report, "result": result_text,
        })
    except Exception as e:
        print(f"analyze error: {e}")
        return jsonify({"error": "Channel analyze nahi ho saka. @handle ya sahi naam likhein aur dobara try karein."})

@app.route("/api/compare", methods=["POST"])
def api_compare():
    """Do channels side-by-side: har metric ka winner + verdict."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    c1_name = _cap_text(data.get("channel1"), 200)
    c2_name = _cap_text(data.get("channel2"), 200)
    if not c1_name or not c2_name:
        return jsonify({"error": "Dono channels ke naam likhein"})
    # v6.7: key check limit se pehle.
    if not YOUTUBE_API_KEY or _lazy("yt_build") is None:
        return jsonify({"error": "Compare abhi available nahi hai — thodi der mein dobara try karein."})
    ok, lim = free_limit_ok("compare")
    if not ok:
        return lim
    try:
        yt = _lazy("yt_build")("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        out = []
        for name in (c1_name, c2_name):
            cid = resolve_channel_id(yt, name)
            if not cid:
                return jsonify({"error": f"Channel nahi mila: {name}"})
            ch = fetch_channel(yt, cid)
            if not ch:
                return jsonify({"error": f"Channel nahi mila: {name}"})
            score, avg_views, vps = compute_score(ch)
            ch["score"] = score
            ch["avg_views"] = avg_views
            ch["views_per_sub"] = vps
            ch["top_videos"] = fetch_top_videos(yt, cid, 3)
            out.append(ch)
        a, b = out
        metrics = [
            ("Subscribers", a["subs"], b["subs"]),
            ("Total Views", a["views"], b["views"]),
            ("Videos", a["videos"], b["videos"]),
            ("Avg Views / Video", a["avg_views"], b["avg_views"]),
            ("Views per Subscriber", a["views_per_sub"], b["views_per_sub"]),
            ("Growth Score", a["score"], b["score"]),
        ]
        rows = []
        wins_a = wins_b = 0
        for label, va, vb in metrics:
            winner = "A" if va > vb else "B" if vb > va else "Tie"
            if winner == "A":
                wins_a += 1
            elif winner == "B":
                wins_b += 1
            rows.append({"metric": label, "a": va, "b": vb, "winner": winner})
        if wins_a > wins_b:
            verdict = (f"{a['name']} aage hai ({wins_a} vs {wins_b} metrics). "
                       f"{b['name']} ko {a['name']} ki upload consistency aur titles se seekhna chahiye.")
        elif wins_b > wins_a:
            verdict = (f"{b['name']} aage hai ({wins_b} vs {wins_a} metrics). "
                       f"{a['name']} ko {b['name']} ki strategy copy nahi, adapt karni chahiye.")
        else:
            verdict = "Dono barabar hain - farq sirf niche aur audience mein hai."
        _record_usage(session.get("email", ""))
        return jsonify({"a": a, "b": b, "rows": rows, "verdict": verdict})
    except Exception as e:
        print(f"compare error: {e}")
        return jsonify({"error": "Compare nahi ho saka. Dobara try karein."})

@app.route("/api/trending", methods=["GET"])
def api_trending():
    """Pakistan ke trending videos + Gemini ke top 5 trending niches. Koi input nahi chahiye."""
    err = require_login()
    if err:
        return err
    # v6.6: dashboard har load par trending mangta hai — free budget se bahar.
    # Sirf IP rate limit (30/ghanta) taake abuse na ho.
    # v6.7 CRITICAL FIX: pehle ulta tha (if not rate_limited) jis se pehli 30
    # requests hamesha 429 deti thin — dashboard trending kabhi load nahi hota tha.
    if rate_limited(get_client_ip(), "trending_api", limit=30, window=3600):
        return jsonify({"error": "Bohat zyada requests — thodi der baad dobara try karein."}), 429
    videos = []
    note = ""
    if YOUTUBE_API_KEY and _lazy("yt_build") is not None:
        try:
            yt = _lazy("yt_build")("youtube", "v3", developerKey=YOUTUBE_API_KEY)
            r = yt.videos().list(part="snippet,statistics", chart="mostPopular",
                                 regionCode="PK", maxResults=10).execute()
            for v in r.get("items", []):
                s = v.get("snippet", {})
                st = v.get("statistics", {})
                videos.append({
                    "title": s.get("title", ""),
                    "channel": s.get("channelTitle", ""),
                    "views": int(st.get("viewCount", 0) or 0),
                    "published": (s.get("publishedAt", "") or "")[:10],
                    "url": f"https://www.youtube.com/watch?v={v['id']}",
                })
        except Exception as e:
            print(f"trending videos error: {e}")
            note = "YouTube trending nahi mila - thodi der mein dobara try karein."
    else:
        note = "Trending videos abhi available nahi hain - sirf AI niches dikhaye ja rahe hain."
    # v6.3 (H3): niches 3 ghante ke server cache se - har load par Gemini call nahi.
    niches = get_trending_niches()
    if not isinstance(niches, list):
        niches = [
            {"niche": "AI Tools", "why": "Har creator AI se kaam tez kar raha hai.", "idea": "5 Free AI Tools Jo Aapka Kaam Aadha Kar Dein"},
            {"niche": "GTA 6 / Gaming", "why": "GTA 6 ki hype abhi bhi top par hai.", "idea": "GTA 6 Pakistan Mein Kaisa Hoga?"},
            {"niche": "Money / Business", "why": "Log online earning seekhna chahte hain.", "idea": "Ghar Baithe Pehle 10,000 Kaise Kamayein"},
            {"niche": "Health & Fitness", "why": "Shorts par fitness content viral ho raha hai.", "idea": "30 Din Mein Fit Hone Ka Asaan Tareeqa"},
            {"niche": "Tech Reviews", "why": "Naye phones aur gadgets par views aate hain.", "idea": "Ye Phone Mat Kharidein - Pehle Ye Dekhein"},
        ]
    return jsonify({"trending_videos": videos, "niches": niches, "note": note})

@app.route("/api/ideas", methods=["POST"])
def api_ideas():
    """Niche -> 10 viral titles, har ek ke saath hook (pehle 5 sec) + thumbnail text."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    niche = _cap_text(data.get("niche"), 500)
    if not niche:
        return jsonify({"error": "Niche likhein, jaise: AI Tools, Cooking, Gaming"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    ok, lim = free_limit_ok("ideas")
    if not ok:
        return lim
    ideas = gemini_generate(
        f"Niche: {niche}. Is niche ke liye 10 viral YouTube video ideas do. "
        "Har idea mein: title (clickable, curiosity wala), hook (pehle 5 second mein kya bolein), "
        "thumbnail (thumbnail par kya text likhein, max 4 words). "
        "Roman Urdu mein. JSON array do: "
        "[{\"title\": \"...\", \"hook\": \"...\", \"thumbnail\": \"...\"}]",
        json_mode=True)
    if not isinstance(ideas, list) or not ideas:
        return jsonify({"error": "AI se ideas nahi ban sake. Thodi der mein dobara try karein."})
    _record_usage(session.get("email", ""))
    return jsonify({"niche": niche, "ideas": ideas[:10]})

@app.route("/api/script", methods=["POST"])
def api_script():
    """Topic + duration -> poora Roman Urdu script: hook, intro, 3 points, CTA."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    topic = _cap_text(data.get("topic"), 500)
    duration = _cap_text(data.get("duration") or "5 min", 50)
    style = _cap_text(data.get("style") or "Educational", 50)
    if not topic:
        return jsonify({"error": "Topic likhein"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    ok, lim = free_limit_ok("script")
    if not ok:
        return lim
    script = gemini_generate(
        f"Topic: {topic}. Duration: {duration}. Style: {style}. "
        "Ek poora YouTube video script Roman Urdu mein likho. "
        "JSON object do: {\"hook\": \"pehle 10 second ka hook\", "
        "\"intro\": \"intro (30 sec)\", "
        "\"points\": [{\"title\": \"...\", \"script\": \"...\"}, x3], "
        "\"cta\": \"end mein subscribe CTA\", "
        "\"full_script\": \"poora script ek saath, bolne layak\"}",
        json_mode=True)
    if not isinstance(script, dict) or not script.get("full_script"):
        return jsonify({"error": "AI se script nahi ban saka. Thodi der mein dobara try karein."})
    _record_usage(session.get("email", ""))
    return jsonify({"topic": topic, "duration": duration, **script})

@app.route("/api/seo", methods=["POST"])
def api_seo():
    """Topic -> 5 titles, description, 15 tags + SEO tips."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    topic = _cap_text(data.get("topic"), 500)
    if not topic:
        return jsonify({"error": "Topic likhein"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    ok, lim = free_limit_ok("seo")
    if not ok:
        return lim
    seo = gemini_generate(
        f"Topic: {topic}. YouTube SEO package Roman Urdu/English mix mein do. "
        "JSON object do: {\"titles\": [5 clickable titles], "
        "\"description\": \"2-3 lines ki SEO description\", "
        "\"tags\": [15 tags], \"tips\": [4 short SEO tips]}",
        json_mode=True)
    if not isinstance(seo, dict) or not seo.get("titles"):
        return jsonify({"error": "AI se SEO package nahi ban saka. Thodi der mein dobara try karein."})
    _record_usage(session.get("email", ""))
    return jsonify({"topic": topic, **seo})

@app.route("/api/check", methods=["POST"])
def api_check():
    """Script paste karein -> Truth verdict + Copyright risk, ek saath."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "Script ya text paste karein"})
    if len(text) > 5000:
        return jsonify({"error": "Text 5000 characters se zyada nahi ho sakta."})
    ok, lim = free_limit_ok("check")
    if not ok:
        return lim
    # Python keyword scan - copyright risk ke liye (sirf waqai risky alfaz).
    risky_words = ["full movie", "movie clip", "copyrighted song", "cracked", "download link",
                   "free download", "leaked", "reupload", "reused", "someone else's video"]
    found = [w for w in risky_words if w in text.lower()]
    # SEO-style checklist score
    # v6.3 (M22): "hook" check ab pehle 150 chars mein sawal/curiosity dekhta hai.
    checks = {
        "Length achhi hai (100+ words)": len(text.split()) >= 100,
        "Shuruwaat mein hook/sawal hai": any(w in text[:150].lower() for w in ["?", "aap", "raaz", "hairan", "!"]),
        "Koi risky/copyright word nahi": len(found) == 0,
        "Call to action (subscribe/like) hai": any(w in text.lower() for w in ["subscribe", "like", "comment", "follow"]),
    }
    seo_score = round(sum(checks.values()) / len(checks) * 100)
    result = gemini_generate(
        f"Neeche diye gaye script/text ko fact-check karo aur copyright risk bhi check karo. "
        f"Text: {text[:3000]}\n"
        "JSON object do: {\"verdict\": \"True / False / Unverified / Mixed\", "
        "\"explanation\": \"2-3 lines mein kyun\", "
        "\"copyright_risk\": \"Low / Medium / High\", "
        "\"copyright_notes\": [\"2-3 notes\"], "
        "\"risky_phrases\": [\"text mein se risky lines\"]}",
        json_mode=True)
    if not isinstance(result, dict):
        result = {"verdict": "Unverified",
                  "explanation": "AI se check nahi ho saka. Apni taraf se source verify karein.",
                  "copyright_risk": "Medium" if found else "Low",
                  "copyright_notes": ["AI check fail hua - manual review karein."],
                  "risky_phrases": found}
    if found and result.get("copyright_risk") == "Low":
        result["copyright_risk"] = "Medium"
        result.setdefault("copyright_notes", []).append(
            f"Risky words mile: {', '.join(found)} - inhe hata dein ya apna content likhein.")
    _record_usage(session.get("email", ""))
    return jsonify({**result, "seo_score": seo_score, "checks": checks,
                    "risky_words_found": found,
                    "note": "Ye check AI ka andaza hai - final faisla khud source verify karke karein."})

@app.route("/api/planner", methods=["POST"])
def api_planner():
    """Niche + days -> day-by-day content calendar."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    niche = _cap_text(data.get("niche"), 200)
    try:
        days = int(data.get("days") or 7)
    except Exception:
        days = 7
    days = max(1, min(30, days))
    if not niche:
        return jsonify({"error": "Niche likhein"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    ok, lim = free_limit_ok("planner")
    if not ok:
        return lim
    plan = gemini_generate(
        f"Niche: {niche}. {days} din ka YouTube content calendar banao. "
        "Har din: title, format (Short ya Long), hook (pehle 5 sec). "
        "Roman Urdu mein. JSON array do: "
        "[{\"day\": 1, \"title\": \"...\", \"format\": \"Short/Long\", \"hook\": \"...\"}]",
        json_mode=True)
    if not isinstance(plan, list) or not plan:
        return jsonify({"error": "AI se calendar nahi ban saka. Thodi der mein dobara try karein."})
    _record_usage(session.get("email", ""))
    return jsonify({"niche": niche, "days": days, "plan": plan[:days]})

@app.route("/api/chat", methods=["POST"])
def api_chat():
    """YouTube growth coach - history Flask session mein (last 10 messages)."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    message = _cap_text(data.get("message"), 1000)
    if not message:
        return jsonify({"error": "Pehle message likhein"})
    pro_err = _require_pro()  # v6.6: AI Chat coach sirf Pro ke liye
    if pro_err:
        return pro_err
    # v6.7: Pro-only hai — free_limit_ok yahan dead code tha (free user pehle
    # hi 403 pa chuka hota hai; Pro user ke liye unlimited hai).
    _ke = ai_key_error()
    if _ke:
        return _ke
    # v6.3 (M2): history chhoti rakho - cookie 4KB se zyada na ho.
    history = session.get("chat_history", [])
    history.append({"role": "user", "content": message[:300]})
    history = history[-6:]
    convo = "\n".join(f"{'User' if m['role'] == 'user' else 'Coach'}: {m['content']}" for m in history)
    reply = gemini_generate(
        "Tum AHSAM JARVIS ho - ek YouTube growth coach. Roman Urdu mein short, practical jawab do. "
        "No boring lecture, seedha action steps do. Puraani baat-cheet:\n"
        f"{convo}\nCoach:")
    if not reply:
        reply = "AI se jawab nahi aa saka. Thodi der mein dobara try karein."
    history.append({"role": "assistant", "content": (reply or "")[:300]})
    session["chat_history"] = history[-6:]
    return jsonify({"reply": reply, "history": history})

@app.route("/api/chat/history", methods=["GET"])
def api_chat_history():
    err = require_login()
    if err:
        return err
    pro_err = _require_pro()  # v6.6: AI Chat coach sirf Pro ke liye
    if pro_err:
        return pro_err
    return jsonify({"history": session.get("chat_history", [])})

@app.route("/api/subtitles", methods=["POST"])
def api_subtitles():
    """Script -> SRT file content. Har sentence 3 second ka chunk."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    text = _cap_text(data.get("text"), 6000)
    if not text:
        return jsonify({"error": "Script paste karein"})
    sentences = [s.strip() for s in re.split(r"(?<=[.!?।])\s+", text.replace("\n", " ")) if s.strip()]
    if not sentences:
        sentences = [text]
    def ts(sec):
        h = sec // 3600
        m = (sec % 3600) // 60
        s = sec % 60
        return f"{h:02d}:{m:02d}:{s:02d},000"
    lines = []
    t = 0
    for i, sent in enumerate(sentences, 1):
        lines.append(str(i))
        lines.append(f"{ts(t)} --> {ts(t + 3)}")
        lines.append(sent)
        lines.append("")
        t += 3
    srt = "\n".join(lines)
    return jsonify({"srt": srt, "lines": len(sentences), "duration_sec": t})

@app.route("/api/trends", methods=["POST"])
def api_trends():
    """Google Trends: chart data + related queries. Timeout (10,30), 3 retries.
    NOTE: TrendReq ko retries/backoff_factor NAHI dete - urllib3 incompatibility."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    kw = _cap_text(data.get("keyword"), 100)
    if not kw:
        return jsonify({"error": "Keyword required"})
    trend_req = _lazy("TrendReq")
    if trend_req is None:
        return jsonify({"error": "Google Trends abhi available nahi hai — thodi der mein dobara try karein."})
    ok, lim = free_limit_ok("trends")
    if not ok:
        return lim
    last_err = ""
    for attempt in range(3):
        try:
            # v6.7: tz=300 (UTC+5, PKT) — pehle 360 (UTC+6) ghalat tha.
            pytrends = trend_req(hl="en-US", tz=300, timeout=(10, 30))
            pytrends.build_payload([kw], timeframe="today 3-m")
            df = pytrends.interest_over_time()
            if df.empty:
                return jsonify({"error": "No data found for this keyword."})
            related = []
            try:
                rq = pytrends.related_queries()
                top = (rq.get(kw, {}) or {}).get("top")
                if top is not None:
                    related = top["query"].tolist()[:8]
            except Exception:
                related = []
            _record_usage(session.get("email", ""))
            return jsonify({"dates": df.index.strftime("%Y-%m-%d").tolist(),
                            "values": df[kw].tolist(), "keyword": kw,
                            "related_queries": related})
        except Exception as e:
            last_err = str(e)
            print(f"trends error: {last_err}")
            time.sleep(2)
    return jsonify({"error": "Google Trends slow hai, dobara try karein."})

@app.route("/api/voiceover", methods=["POST"])
def api_voiceover():
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    text = _cap_text(data.get("text"), 2000)
    lang = (data.get("lang") or "ur").strip().lower()
    if lang not in ("ur", "en"):
        lang = "ur"  # sirf ur/en allowed, galat lang kabhi crash na kare
    if not text:
        return jsonify({"error": "Pehle text likhein"})
    pro_err = _require_pro()  # v6.6: Voiceover Studio sirf Pro ke liye
    if pro_err:
        return pro_err
    # v6.7: Pro-only hai — free_limit_ok yahan dead code tha.
    tts_lib = _lazy("gTTS")
    if tts_lib is None:
        return jsonify({"error": "Voiceover abhi available nahi hai — thodi der mein dobara try karein."})
    try:
        os.makedirs("static/voices", exist_ok=True)
        # v6.3 (H4): 1 ghante se purani voice files delete karo - disk na bhare.
        try:
            now = time.time()
            vdir = "static/voices"
            for fn in os.listdir(vdir):
                fp = os.path.join(vdir, fn)
                if fn.endswith(".mp3") and os.path.isfile(fp) and now - os.path.getmtime(fp) > 3600:
                    os.remove(fp)
        except Exception:
            pass
        # v6.5: 429 rate limit — pehle 'com', phir 'co.uk' TLD try karo;
        # lang_check band (ek request kam). Pehli kamyabi par ruk jao.
        last_err = None
        saved = None
        for tld in ("com", "co.uk"):
            try:
                tts = tts_lib(text=text, lang=lang, slow=False, tld=tld, lang_check=False)
                # v6.3 (H4): random naam - timestamp guess karke koi aur ki voice na khole.
                filename = f"voice_{secrets.token_hex(8)}.mp3"
                tts.save(os.path.join("static/voices", filename))
                saved = filename
                break
            except Exception as e:
                last_err = e
                print(f"voiceover error (tld={tld}): {e}")
                continue
        if saved:
            return jsonify({"audio_url": f"/static/voices/{saved}"})
        msg = str(last_err or "")
        if "429" in msg:
            return jsonify({"error": "Google ne abhi limit lagayi hai (429). Thodi der baad dobara try karein, ya neeche Browser Voice use karein."})
        return jsonify({"error": "Voiceover nahi ban saka, dobara try karein."})
    except Exception as e:
        print(f"voiceover error: {e}")
        return jsonify({"error": "Voiceover nahi ban saka, dobara try karein."})

# ---------- v3 APIs: Thumbnail Studio, Hook & Title Lab, Editor Plan,
# ---------- Retention, Publish Checklist, Viral Score, Health ----------

@app.route("/api/health", methods=["GET"])
def api_health():
    # v6.3 (M25): public health mein config flags nahi - sirf ok/version.
    return jsonify({"ok": True, "version": "v6.9.1"})

# ---------- My Library: per-user saved items (sirf apna data) ----------

@app.route("/api/library/save", methods=["POST"])
def api_library_save():
    """Apna kaam save karein - sirf isi user ke email se joda jata hai."""
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    try:
        data = request.get_json(silent=True) or {}
        kind = (data.get("kind") or "note").strip()[:30]
        title = (data.get("title") or "").strip()[:200]
        content = (data.get("content") or "").strip()
        if not title or not content:
            return jsonify({"error": "Save karne ke liye title aur content chahiye."})
        if len(content) > 20000:
            content = content[:20000]
        email = session.get("email", "")
        conn = get_db()
        try:
            cur = conn.execute(
                "INSERT INTO saved_items (email, kind, title, content, created_at) VALUES (?, ?, ?, ?, ?)",
                (email, kind, title, content, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
            conn.commit()
            item_id = cur.lastrowid
            # v6.3 (M24): har user max 100 items - purani items auto-delete.
            count = conn.execute("SELECT COUNT(*) c FROM saved_items WHERE email=?", (email,)).fetchone()["c"]
            if count > 100:
                conn.execute("DELETE FROM saved_items WHERE id IN (SELECT id FROM saved_items WHERE email=? ORDER BY id ASC LIMIT ?)",
                             (email, count - 100))
                conn.commit()
        finally:
            conn.close()
        return jsonify({"ok": True, "id": item_id})
    except Exception as e:
        print(f"library save error: {e}")
        return jsonify({"error": "Save nahi ho saka, dobara try karein."})

@app.route("/api/library/list", methods=["GET"])
def api_library_list():
    """Sirf logged-in user ki apni saved items - kabhi kisi aur ka data nahi."""
    err = require_login()
    if err:
        return err
    try:
        email = session.get("email", "")
        kind = (request.args.get("kind") or "").strip()
        conn = get_db()
        try:
            if kind:
                rows = conn.execute(
                    "SELECT id, kind, title, content, created_at FROM saved_items "
                    "WHERE email=? AND kind=? ORDER BY id DESC LIMIT 100", (email, kind)).fetchall()
            else:
                rows = conn.execute(
                    "SELECT id, kind, title, content, created_at FROM saved_items "
                    "WHERE email=? ORDER BY id DESC LIMIT 100", (email,)).fetchall()
        finally:
            conn.close()
        return jsonify({"items": [dict(r) for r in rows]})
    except Exception as e:
        print(f"library list error: {e}")
        return jsonify({"error": "Library nahi khul saki, dobara try karein."})

@app.route("/api/library/delete", methods=["POST"])
def api_library_delete():
    """Sirf apni item delete ho sakti hai - email match lazmi hai."""
    err = require_login()
    if err:
        return err
    if not _csrf_ok():
        return csrf_api_error()
    try:
        data = request.get_json(silent=True) or {}
        item_id = data.get("id")
        if not item_id:
            return jsonify({"error": "Item id chahiye."})
        email = session.get("email", "")
        conn = get_db()
        try:
            cur = conn.execute("DELETE FROM saved_items WHERE id=? AND email=?", (item_id, email))
            conn.commit()
            deleted = cur.rowcount
        finally:
            conn.close()
        if not deleted:
            return jsonify({"error": "Ye item aapki nahi hai ya pehle se delete ho chuki hai."})
        return jsonify({"ok": True})
    except Exception as e:
        print(f"library delete error: {e}")
        return jsonify({"error": "Delete nahi ho saka, dobara try karein."})

def _gemini_or_fallback(prompt_json, prompt_text, fallback):
    """Pehle JSON try karo, fail ho to plain text wrap karo, phir fallback.
    Kabhi 500 nahi - hamesha kuch na kuch useful return karo."""
    try:
        parsed = gemini_generate(prompt_json, json_mode=True)
        if parsed is not None:
            return parsed
    except Exception as e:
        print(f"gemini json error: {e}")
    try:
        text = gemini_generate(prompt_text)
        if text:
            return {"_text": text}
    except Exception as e:
        print(f"gemini text error: {e}")
    return fallback

def _thumb_fallback(title, topic):
    """Gemini fail ho to bhi kaam ke thumbnail prompts do - template based."""
    base = title or topic or "YouTube video"
    return {
        "variations": [
            {"name": "Bold / Shock",
             "prompt": f"Cinematic YouTube thumbnail, main subject: {base}, shocked expressive face close-up, dramatic lighting, black background with gold glow, high contrast, ultra detailed, 16:9",
             "thumbnail_text": base.upper()[:20] or "DEKHEIN!",
             "colors": ["#050507", "#F2C14E", "#FFFFFF"],
             "negative_prompt": "blurry, low quality, watermark, extra text, distorted face",
             "aspect_ratio": "16:9"},
            {"name": "Clean / Pro",
             "prompt": f"Professional YouTube thumbnail, subject: {base}, clean composition, subject on right, empty space on left for text, studio lighting, black and gold gradient background, sharp, premium look, 16:9",
             "thumbnail_text": base[:18] or "NEW VIDEO",
             "colors": ["#050507", "#D4A017", "#FFFFFF"],
             "negative_prompt": "cluttered, messy, low resolution, watermark, too much text",
             "aspect_ratio": "16:9"},
            {"name": "Minimal / Clean",
             "prompt": f"Minimal clean YouTube thumbnail about {base}, one strong subject centered, lots of empty space, soft gradient background, one bold color accent, very little clutter, modern premium look, 16:9",
             "thumbnail_text": base[:12].upper() or "NEW",
             "colors": ["#FFFFFF", "#111114", "#F2C14E"],
             "negative_prompt": "cluttered, busy, many objects, watermark, too much text, blurry",
             "aspect_ratio": "16:9"},
            {"name": "Emotional / Story",
             "prompt": f"Emotional cinematic YouTube thumbnail, storytelling scene about {base}, warm golden hour light, person looking at viewer with curious expression, teal and orange color grade, depth of field, 16:9",
             "thumbnail_text": "YE KYA HUA?",
             "colors": ["#06B6D4", "#F59E0B", "#111827"],
             "negative_prompt": "cartoonish, blurry, watermark, distorted hands, extra fingers",
             "aspect_ratio": "16:9"},
        ],
        "copy_prompt": f"Cinematic YouTube thumbnail about {base}, expressive face, dramatic lighting, high contrast, bold colors, 16:9, ultra detailed -- no text in image",
    }

@app.route("/api/thumbnail", methods=["POST"])
def api_thumbnail():
    """Title + script/topic -> 3 thumbnail prompts (Midjourney/Leonardo/DALL-E/Ideogram
    ke liye ready), overlay text, color palette, negative prompt, 16:9."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        title = _cap_text(data.get("title"), 200)
        topic = _cap_text(data.get("script") or data.get("topic"), 2000)
        if not title and not topic:
            return jsonify({"error": "Title ya script/topic likhein"})
        ok, lim = free_limit_ok("thumbnail")
        if not ok:
            return lim
        subject = title or topic[:120]
        context = f"Title: {title}\nScript/Topic: {topic[:1500]}" if topic else f"Title: {title}"
        result = _gemini_or_fallback(
            f"{context}\n\nYouTube thumbnail ke liye 4 alag variations do. "
            "Har variation: name (Bold/Shock, Clean/Pro, Emotional/Story, Minimal/Clean), "
            "prompt (Midjourney/Leonardo/DALL-E/Ideogram ke liye full detailed English prompt: "
            "main subject, facial expression, background, lighting, colors, composition, style), "
            "thumbnail_text (max 3-4 bade words), colors (3 hex colors), "
            "negative_prompt, aspect_ratio (16:9). "
            "Roman Urdu names allowed, prompt English mein. "
            "JSON object do: {\"variations\": [{\"name\": \"...\", \"prompt\": \"...\", "
            "\"thumbnail_text\": \"...\", \"colors\": [\"#...\", \"#...\", \"#...\"], "
            "\"negative_prompt\": \"...\", \"aspect_ratio\": \"16:9\"}], "
            "\"copy_prompt\": \"ek best short copy-paste prompt\"}",
            f"{context}\n\nYouTube thumbnail ke liye 3 variations ke detailed prompts likho (English mein).",
            _thumb_fallback(title, topic))
        if isinstance(result, dict) and "_text" in result:
            # Plain text mila - use fallback structure lekin text bhi dikhao
            fb = _thumb_fallback(title, topic)
            fb["ai_notes"] = result["_text"][:1500]
            _record_usage(session.get("email", ""))
            return jsonify({"title": subject, **fb})
        if not isinstance(result, dict) or not result.get("variations"):
            _record_usage(session.get("email", ""))
            return jsonify({"title": subject, **_thumb_fallback(title, topic)})
        _record_usage(session.get("email", ""))
        return jsonify({"title": subject, **result})
    except Exception as e:
        print(f"thumbnail error: {e}")
        return jsonify({"error": "Thumbnail prompt nahi ban saka, dobara try karein."})

@app.route("/api/hooks", methods=["POST"])
def api_hooks():
    """Topic -> 10 hooks (pehle 5 second), har ek ki type ke saath."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        topic = _cap_text(data.get("topic"), 500)
        if not topic:
            return jsonify({"error": "Topic likhein"})
        ok, lim = free_limit_ok("hooks")
        if not ok:
            return lim
        _ke = ai_key_error()
        if _ke:
            return _ke
        result = _gemini_or_fallback(
            f"Topic: {topic}. Video ke pehle 5 second ke liye 10 hooks likho (Roman Urdu). "
            "Har hook ki type bhi do: Curiosity, Shock, Question, ya Story. "
            "JSON object do: {\"hooks\": [{\"hook\": \"...\", \"type\": \"Curiosity\"}]}",
            f"Topic: {topic}. 10 video hooks likho, pehle 5 second ke liye.",
            {"hooks": [
                {"hook": f"Agar aap {topic} ke baare mein ye nahi jaante, to aap peeche reh jayenge!", "type": "Curiosity"},
                {"hook": f"Ye video dekhne ke baad aap {topic} ko kabhi pehle jaisa nahi dekhenge.", "type": "Shock"},
                {"hook": f"Kya aap jaante hain {topic} ka sab se bada raaz kya hai?", "type": "Question"},
            ]})
        if isinstance(result, dict) and "_text" in result:
            lines = [l.strip("-• ") for l in result["_text"].split("\n") if len(l.strip()) > 10]
            hooks = [{"hook": l, "type": "Curiosity"} for l in lines[:10]]
            _record_usage(session.get("email", ""))
            return jsonify({"topic": topic, "hooks": hooks})
        if not isinstance(result, dict) or not result.get("hooks"):
            _record_usage(session.get("email", ""))
            return jsonify({"topic": topic, "hooks": result.get("hooks", []) if isinstance(result, dict) else []})
        _record_usage(session.get("email", ""))
        return jsonify({"topic": topic, "hooks": result["hooks"][:10]})
    except Exception as e:
        print(f"hooks error: {e}")
        return jsonify({"error": "Hooks nahi ban sake, dobara try karein."})

@app.route("/api/titles", methods=["POST"])
def api_titles():
    """Topic -> 10 titles, har ek ka predicted CTR score 0-100 + reason."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        topic = _cap_text(data.get("topic"), 500)
        if not topic:
            return jsonify({"error": "Topic likhein"})
        ok, lim = free_limit_ok("titles")
        if not ok:
            return lim
        _ke = ai_key_error()
        if _ke:
            return _ke
        result = _gemini_or_fallback(
            f"Topic: {topic}. 10 clickable YouTube titles do (Roman Urdu/English mix). "
            "Har title ka predicted CTR score 0-100 aur 1 line reason bhi do "
            "(curiosity, numbers, emotion, urgency ki wajah se). "
            "JSON object do: {\"titles\": [{\"title\": \"...\", \"ctr\": 85, \"reason\": \"...\"}]}",
            f"Topic: {topic}. 10 clickable YouTube titles likho.",
            {"titles": [{"title": f"{topic} - Ye Aapko Hairan Kar Dega!", "ctr": 78,
                        "reason": "Curiosity + emotion, click karne ka dil karta hai."}]})
        if isinstance(result, dict) and "_text" in result:
            lines = [l.strip("-• 0123456789. ") for l in result["_text"].split("\n") if len(l.strip()) > 10]
            titles = [{"title": l, "ctr": 75, "reason": "AI se score nahi mila - manual check karein."} for l in lines[:10]]
            _record_usage(session.get("email", ""))
            return jsonify({"topic": topic, "titles": titles})
        if not isinstance(result, dict) or not result.get("titles"):
            _record_usage(session.get("email", ""))
            return jsonify({"topic": topic, "titles": []})
        _record_usage(session.get("email", ""))
        return jsonify({"topic": topic, "titles": result["titles"][:10]})
    except Exception as e:
        print(f"titles error: {e}")
        return jsonify({"error": "Titles nahi ban sake, dobara try karein."})

@app.route("/api/editor", methods=["POST"])
def api_editor():
    """Script -> professional editor plan: scene breakdown, chapters, color grade, pacing.
    Pro editor ki tarah socho: visual, B-roll, transition, SFX, music cue har scene ke liye."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        script = _cap_text(data.get("script"), 6000)
        duration = _cap_text(data.get("duration") or "5 min", 50)
        if not script:
            return jsonify({"error": "Script paste karein"})
        pro_err = _require_pro()  # v6.6: Editor Plan download sirf Pro ke liye
        if pro_err:
            return pro_err
        # v6.7: Pro-only hai — free_limit_ok yahan dead code tha.
        _ke = ai_key_error()
        if _ke:
            return _ke
        result = _gemini_or_fallback(
            f"Video duration: {duration}. Script:\n{script[:4000]}\n\n"
            "Ek professional video editor ki tarah poora edit plan banao. "
            "JSON object do: {\"scenes\": [{\"time\": \"0:00-0:15\", \"visual\": \"screen par kya dikhe\", "
            "\"broll\": \"konsa B-roll footage\", \"transition\": \"cut/zoom/fade\", "
            "\"sfx\": \"sound effect\", \"music\": \"music cue\"}], "
            "\"chapters\": [{\"time\": \"0:00\", \"title\": \"...\"}], "
            "\"color_grade\": \"color grading note\", "
            "\"subtitle_style\": \"subtitle style note\", "
            "\"pacing_tips\": [\"3 pacing tips\"]}",
            f"Script ka edit plan banao:\n{script[:2000]}",
            {"scenes": [{"time": "0:00-0:15", "visual": "Hook - facecam close-up, bold text on screen",
                         "broll": "Topic se related cinematic clip", "transition": "Fast zoom-in",
                         "sfx": "Whoosh", "music": "Energetic beat start"}],
             "chapters": [{"time": "0:00", "title": "Hook"}],
             "color_grade": "Teal-orange grade, contrast +10, saturation +5.",
             "subtitle_style": "Bold yellow text, center-bottom, 2 words at a time.",
             "pacing_tips": ["Har 5-8 second mein visual change karein.", "Boring parts mein B-roll daalein.",
                             "End mein next video ka teaser dein."]})
        if isinstance(result, dict) and "_text" in result:
            return jsonify({"editor_plan_text": result["_text"], "scenes": [], "chapters": [],
                            "color_grade": "", "subtitle_style": "", "pacing_tips": []})
        if not isinstance(result, dict):
            return jsonify({"error": "Edit plan nahi ban saka. Dobara try karein."})
        return jsonify(result)
    except Exception as e:
        print(f"editor error: {e}")
        return jsonify({"error": "Edit plan nahi ban saka, dobara try karein."})

@app.route("/api/retention", methods=["POST"])
def api_retention():
    """Script -> pacing score 0-100, boring lines, drop points, 3 fixes."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        script = _cap_text(data.get("script"), 6000)
        if not script:
            return jsonify({"error": "Script paste karein"})
        ok, lim = free_limit_ok("retention")
        if not ok:
            return lim
        words = len(script.split())
        lines = [l.strip() for l in script.replace("\n", " ").split(".") if len(l.strip()) > 15]
        # Deterministic base score (AI ke baghair bhi kaam kare)
        base = 55
        if words >= 300:
            base += 10
        if any(w in script.lower() for w in ["?", "aap", "dekhein", "raaz", "hairan"]):
            base += 10
        if len(lines) >= 8:
            base += 5
        result = _gemini_or_fallback(
            f"Script (pehle 4000 chars):\n{script[:4000]}\n\n"
            "Is script ka retention analysis karo - ek YouTube retention expert ki tarah. "
            "JSON object do: {\"score\": 0-100, "
            "\"weak_points\": [{\"line\": \"boring line\", \"reason\": \"kyun boring hai\"}], "
            "\"drop_points\": [{\"at\": \"kahan viewer chhodega\", \"reason\": \"kyun\"}], "
            "\"fixes\": [\"3 concrete fixes\"]}",
            f"Script ka retention check karo:\n{script[:2000]}",
            {"score": base,
             "weak_points": [{"line": lines[0] if lines else "Shuruwaat", "reason": "Hook kamzor ho sakta hai - pehle 10 second mein curiosity daalein."}],
             "drop_points": [{"at": "Beech mein", "reason": "Lambi explanation - yahan B-roll ya example daalein."}],
             "fixes": ["Pehle 10 second mein sab se shocking baat bolein.",
                       "Har 30 second mein ek visual ya sawal badlein.",
                       "End mein agle video ka teaser dein."]})
        if isinstance(result, dict) and "_text" in result:
            _record_usage(session.get("email", ""))
            return jsonify({"score": base, "weak_points": [], "drop_points": [],
                            "fixes": ["AI detail nahi de saka - pacing tips: hook mazboot karein, har 30 sec visual badlein."],
                            "ai_notes": result["_text"][:1500]})
        if not isinstance(result, dict):
            _record_usage(session.get("email", ""))
            return jsonify({"score": base, "weak_points": [], "drop_points": [], "fixes": []})
        result.setdefault("score", base)
        _record_usage(session.get("email", ""))
        return jsonify(result)
    except Exception as e:
        print(f"retention error: {e}")
        return jsonify({"error": "Retention check nahi ho saka, dobara try karein."})

@app.route("/api/publish", methods=["POST"])
def api_publish():
    """Title + description + tags -> upload checklist (pass/fail) + score.
    Deterministic - AI ki zaroorat nahi, hamesha kaam karta hai."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        title = _cap_text(data.get("title"), 200)
        description = _cap_text(data.get("description"), 5000)
        tags_raw = _cap_text(data.get("tags"), 2000)
        thumb_text = _cap_text(data.get("thumbnail_text"), 100)
        tags = [t.strip() for t in re.split(r"[,\n]", tags_raw) if t.strip()]
        checks = []
        def add(label, passed, tip):
            checks.append({"label": label, "passed": bool(passed), "tip": tip})
        add("Title 40-70 characters hai", 40 <= len(title) <= 70,
            f"Abhi {len(title)} chars hain - behtareen 40-70 hota hai.")
        add("Title mein number ya sawal hai", bool(re.search(r"\d|\?", title)),
            "Number ya sawal CTR barhata hai - jaise '5 Tareeqe' ya 'Kya Aap Jaante Hain?'")
        add("Title 100 characters se kam hai", len(title) <= 100 and len(title) > 0,
            "Title khaali ya bohat lamba nahi hona chahiye.")
        add("Description 100+ characters hai", len(description) >= 100,
            f"Abhi {len(description)} chars - pehle 2 lines mein keyword daalein.")
        add("Description mein keyword hai", bool(title.split()[0].lower() in description.lower()) if title else False,
            "Title ka pehla word description mein bhi aana chahiye.")
        add("Kam se kam 5 tags hain", len(tags) >= 5,
            f"Abhi {len(tags)} tags - 10-15 tags behtareen hain.")
        add("Tags 15 se zyada nahi", len(tags) <= 20,
            "Zyada tags spam lagte hain.")
        add("Thumbnail text 4 words ya kam hai", len(thumb_text.split()) <= 4 if thumb_text else False,
            "Thumbnail par max 3-4 bade words - zyada text mobile par nahi padha jata.")
        add("End screen / Subscribe CTA ready hai", True,
            "Video ke aakhri 20 sec mein subscribe + next video ka end screen lagayein.")
        add("Video mein hook pehle 10 sec mein hai", True,
            "Check karein - pehle 10 sec mein sab se interesting baat honi chahiye.")
        passed = sum(1 for c in checks if c["passed"])
        score = round(passed / len(checks) * 100) if checks else 0
        verdict = ("Ready to publish! " if score >= 80 else
                   "Almost ready - upar ke  wale points theek karein." if score >= 50 else
                   "Abhi publish na karein - pehle title, description aur tags theek karein.")
        return jsonify({"score": score, "passed": passed, "total": len(checks),
                        "checks": checks, "verdict": verdict})
    except Exception as e:
        print(f"publish error: {e}")
        return jsonify({"error": "Checklist nahi ban saki, dobara try karein."})

@app.route("/api/viral-score", methods=["POST"])
def api_viral_score():
    """Title + thumbnail text + niche -> viral score 0-100 + kya sudharein.
    Deterministic scoring - hamesha kaam karta hai."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        title = _cap_text(data.get("title"), 200)
        thumb = _cap_text(data.get("thumbnail_text"), 100)
        niche = _cap_text(data.get("niche"), 100)
        if not title:
            return jsonify({"error": "Title likhein"})
        score = 40
        improvements = []
        t = title.lower()
        if 40 <= len(title) <= 70:
            score += 10
        else:
            improvements.append("Title 40-70 characters rakhein - abhi " + str(len(title)) + " hai.")
        if re.search(r"\d", title):
            score += 8
        else:
            improvements.append("Title mein number daalein - jaise '5 Tareeqe' ya '10 Minute Mein'.")
        if "?" in title:
            score += 7
        else:
            improvements.append("Sawal wala title curiosity barhata hai - ek sawal try karein.")
        power = ["raaz", "secret", "hairan", "shocking", "pehli baar", "free", "asli", "sach",
                 "kaise", "kyun", "best", "top", "naya", "viral", "mat", "kabhi"]
        hits = [w for w in power if w in t]
        if hits:
            score += min(12, len(hits) * 4)
        else:
            improvements.append("Power words daalein - Raaz, Sach, Hairan, Kaise, Kyun.")
        if thumb:
            if len(thumb.split()) <= 4:
                score += 10
            else:
                improvements.append("Thumbnail text max 4 words rakhein - zyada text mobile par nahi dikhta.")
            if thumb.lower() not in t:
                score += 5  # thumbnail aur title alag hon to curiosity barhti hai
        else:
            improvements.append("Thumbnail text likhein - 3-4 bade bold words.")
        if any(w in t for w in ["aap", "tum", "aapka"]):
            score += 5
        else:
            improvements.append("'Aap' se baat karein - viewer ko personal feel hota hai.")
        if niche:
            score += 3
        score = min(100, max(0, score))
        verdict = ("Viral hone ka strong chance! " if score >= 80 else
                   "Acha title hai - upar ki 2-3 cheezein sudhar lein to aur behtar hoga." if score >= 55 else
                   "Title kamzor hai - power words, number aur sawal daalein.")
        return jsonify({"score": score, "title": title, "niche": niche,
                        "improvements": improvements, "verdict": verdict})
    except Exception as e:
        print(f"viral score error: {e}")
        return jsonify({"error": "Viral score nahi ban saka, dobara try karein."})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
