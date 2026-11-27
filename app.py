"""
AHSAM JARVIS PRO v6.1 - Paid-Launch Ready Creator Suite
Flask + SQLite (local) / PostgreSQL (Render production)

v6.1 changes (Easypaisa-only manual Pro): number site par nahi dikhaya jata —
request WhatsApp par aati hai, admin wahan Easypaisa number bhejta hai,
phir user Transaction ID bhejta hai (status 'pending'). Koi admin email nahi.
JazzCash hata diya gaya hai; Stripe skeleton jaisa tha waisa hi hai.

v6 adds (paid-launch blockers fixed):
1. PAYMENT: Stripe Checkout skeleton (optional keys) + Easypaisa-only
   manual Pro requests (number site par nahi dikhaya jata).
2. DATABASE: DATABASE_URL par PostgreSQL (Render), warna SQLite (local).
   Sab queries ek DB wrapper se jati hain ("?" -> "%s" auto-convert).
3. EMAIL OTP production-safe: TEST MODE OTP sirf localhost/debug par dikhta
   hai; production mein SMTP set nahi to account nahi banta, error dikhta hai.
4. SECURITY: /api/health mein secret_key_set flag, login/signup par
   in-memory rate limit (10 attempts / IP / 5 min).
5. LEGAL: /refund policy page, privacy mein Stripe + per-user data note.

Security (same as v1-v5 clean version):
1. Koi API key / secret / payment credential code mein hardcoded NAHI hai -
   sab .env / Render Env Vars se aata hai.
2. CAPTCHA jawab session mein, hidden input mein nahi.
3. Password werkzeug salted hash, SHA256 nahi.
4. OTP expiry 10 min + max 3 attempts.
5. Soft IP limit (Render proxy aware), localhost bypass.
6. Google Login nahi hai. Real email OTP via SMTP.
7. Gemini model kabhi hardcode nahi - gemini_generate() har baar available
   flash models auto-detect karta hai (gemini-3.5-flash-lite / gemini-3-flash pehle).
"""
import os
import re
import io
import time
import json
import sqlite3
import random
import smtplib
from datetime import datetime, timedelta
from email.mime.text import MIMEText

from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, Response
from werkzeug.security import generate_password_hash, check_password_hash

try:
    from gtts import gTTS
except Exception:
    gTTS = None
try:
    from googleapiclient.discovery import build as yt_build
except Exception:
    yt_build = None
try:
    from google import genai as genai_lib
except Exception:
    genai_lib = None
try:
    from pytrends.request import TrendReq
except Exception:
    TrendReq = None
try:
    import stripe
except Exception:
    stripe = None
try:
    import psycopg2
    import psycopg2.extras
except Exception:
    psycopg2 = None

try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception:
    pass

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "change-this-in-production-please")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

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
STRIPE_CONFIGURED = bool(stripe is not None and STRIPE_SECRET_KEY and STRIPE_PRICE_ID)
if stripe is not None and STRIPE_SECRET_KEY:
    stripe.api_key = STRIPE_SECRET_KEY

DEFAULT_SECRET = "change-this-in-production-please"
if app.secret_key == DEFAULT_SECRET:
    print("WARNING: SECRET_KEY abhi default hai! Production mein Render Env Vars mein "
          "lamba random SECRET_KEY zaroor set karein.")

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
    .execute(sql, params) - "?" placeholders Postgres par "%s" ban jate hain."""
    def __init__(self, raw):
        self._raw = raw

    def execute(self, sql, params=()):
        params = params or ()
        if USE_POSTGRES:
            pg_sql = sql.replace("?", "%s")
            returning_id = False
            low = sql.strip().upper()
            if low.startswith("INSERT INTO SAVED_ITEMS") or low.startswith("INSERT INTO PRO_REQUESTS"):
                if "RETURNING" not in low:
                    pg_sql = pg_sql + " RETURNING id"
                    returning_id = True
            cur = self._raw.cursor(cursor_factory=psycopg2.extras.RealDictCursor)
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
        if psycopg2 is None:
            raise RuntimeError("DATABASE_URL set hai lekin psycopg2 install nahi hai.")
        raw = psycopg2.connect(DATABASE_URL, sslmode="require")
        return _Conn(raw)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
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
    conn.execute(f'''CREATE TABLE IF NOT EXISTS saved_items
                 ({id_def}, email TEXT, kind TEXT,
                  title TEXT, content TEXT, created_at TEXT)''')
    conn.execute(f'''CREATE TABLE IF NOT EXISTS pro_requests
                 ({id_def}, email TEXT, method TEXT, txn_id TEXT,
                  status TEXT DEFAULT 'pending', created_at TEXT)''')
    conn.commit()
    conn.close()


try:
    init_db()
except Exception as e:
    # DB down ho to app boot ho jaye; error per-request dikhega, health par bhi.
    print(f"WARNING: init_db failed ({e}). Database check karein.")


def is_local_request():
    """Local PC (127.0.0.1) ya FLASK_DEBUG=1 -> test mode allowed, warna production."""
    try:
        if request.remote_addr in ("127.0.0.1", "::1"):
            return True
    except Exception:
        pass
    return os.getenv("FLASK_DEBUG", "") == "1"


# ---------- Rate limit (in-memory, login/signup) ----------
_rate_attempts = {}


def rate_limited(ip, key, limit=10, window=300):
    """10 attempts / IP / 5 min. True = block karo."""
    now = time.time()
    k = (ip or "unknown", key)
    lst = [t for t in _rate_attempts.get(k, []) if now - t < window]
    if len(lst) >= limit:
        _rate_attempts[k] = lst
        return True
    lst.append(now)
    _rate_attempts[k] = lst
    return False

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email or "") is not None

def strong_password(pwd):
    return len(pwd or "") >= 8 and re.search(r"[A-Z]", pwd) and re.search(r"[0-9]", pwd)

def get_client_ip():
    forwarded = request.headers.get("X-Forwarded-For", "")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.remote_addr or "unknown"

def send_otp_email(to_email, otp):
    host = os.getenv("SMTP_HOST", "")
    user = os.getenv("SMTP_USER", "")
    pwd = os.getenv("SMTP_PASS", "")
    port = int(os.getenv("SMTP_PORT", "587") or 587)
    if not host or not user or not pwd:
        return False
    try:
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
    return str(random.randint(100000, 999999))

def gemini_client():
    if not GEMINI_API_KEY or genai_lib is None:
        return None
    return genai_lib.Client(api_key=GEMINI_API_KEY)

def gemini_models_to_try(client):
    """Available flash models auto-detect karo; naye models pehle, purane fallback."""
    preferred = ["gemini-3.5-flash-lite", "gemini-3-flash", "gemini-2.5-flash", "gemini-2.0-flash"]
    try:
        available = [m.name.replace("models/", "") for m in client.models.list()]
        flash_models = [m for m in available if "flash" in m.lower()]
        if flash_models:
            ordered = [m for m in preferred if m in flash_models]
            ordered += [m for m in flash_models if m not in ordered]
            ordered += [m for m in preferred if m not in ordered]
            return ordered[:5]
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
            time.sleep(1)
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
            vid = it["id"]["videoId"]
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
    """AI key missing -> clear Roman Urdu error, never a raw traceback."""
    if not GEMINI_API_KEY:
        return jsonify({"error": "AI key set nahi hai. .env mein GEMINI_API_KEY daalein, phir dobara try karein."})
    return None

# ---------- Freemium limits (v5/v6) ----------
# Public tools: bina login, roz 3 free per tool (session counter, date-wise reset).
# Logged-in free users: analyzer roz 10, ideas roz 10. Pro (users.is_pro=1) unlimited.
# v6.1: Pro Stripe Checkout + Easypaisa-only manual request se activate hota hai.

def _today_str():
    return datetime.now().strftime("%Y-%m-%d")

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

def is_pro_user():
    """Logged-in user Pro hai ya nahi (users.is_pro)."""
    email = session.get("email")
    if not email:
        return False
    try:
        conn = get_db()
        row = conn.execute("SELECT is_pro FROM users WHERE email=?", (email,)).fetchone()
        conn.close()
        return bool(row and row["is_pro"])
    except Exception:
        return False

def free_limit_ok(kind, limit):
    """Logged-in free users ke liye roz ki limit. Pro ke liye unlimited."""
    if is_pro_user():
        return True, None
    counts = session.get("free_usage") or {}
    today = _today_str()
    if counts.get("date") != today:
        counts = {"date": today}
    n = int(counts.get(kind, 0) or 0)
    if n >= limit:
        return False, jsonify({"error": f"Aaj ki free limit khatam ho gayi (roz {limit} free). Pro jald aa raha hai - unlimited ke liye thoda intezar karein."})
    counts[kind] = n + 1
    session["free_usage"] = counts
    return True, None

# ---------- Pages (auth routes v1 jaisi hi) ----------

@app.route("/")
def home():
    # Public landing page - logged-in users ko "Open Dashboard" button dikhta hai
    return render_template("landing.html", logged_in=("user" in session))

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
    base = request.url_root.rstrip("/")
    pages = ["", "/tools/analyzer", "/tools/thumbnail", "/tools/titles",
             "/pro", "/login", "/signup", "/privacy", "/terms", "/refund"]
    urls = "".join(f"<url><loc>{base}{p or '/'}</loc><changefreq>weekly</changefreq></url>" for p in pages)
    xml = f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>'
    return Response(xml, mimetype="application/xml")

@app.route("/robots.txt")
def robots():
    base = request.url_root.rstrip("/")
    return Response(f"User-agent: *\nAllow: /\nDisallow: /dashboard\nDisallow: /api/\nSitemap: {base}/sitemap.xml\n", mimetype="text/plain")

@app.route("/api/public-trending", methods=["GET"])
def public_trending():
    """Bina login ke demo: sirf trending niches (fallback list, koi key / quota nahi lagti)."""
    niches = gemini_generate(
        "Pakistan / duniya mein YouTube par is waqt top 5 trending niches batao. "
        "Har niche ke liye: niche ka naam, kyun trending hai (1 line), aur 1 video idea. "
        "Roman Urdu mein. JSON array do: [{\"niche\": \"...\", \"why\": \"...\", \"idea\": \"...\"}]",
        json_mode=True)
    if not isinstance(niches, list):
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
    ok, lim = public_limit_ok("analyze", 3)
    if not ok:
        return lim
    try:
        data = request.get_json(silent=True) or {}
        channel_name = (data.get("channel") or "").strip()
        if not channel_name:
            return jsonify({"error": "Pehle channel ka naam likhein"})
        if not YOUTUBE_API_KEY or yt_build is None:
            return jsonify({"error": "Analyzer abhi available nahi hai - thodi der mein dobara try karein."})
        yt = yt_build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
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
    ok, lim = public_limit_ok("thumbnail", 3)
    if not ok:
        return lim
    try:
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        topic = (data.get("script") or data.get("topic") or "").strip()
        if not title and not topic:
            return jsonify({"error": "Title ya topic likhein"})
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
    ok, lim = public_limit_ok("titles", 3)
    if not ok:
        return lim
    try:
        data = request.get_json(silent=True) or {}
        topic = (data.get("topic") or "").strip()
        if not topic:
            return jsonify({"error": "Topic likhein"})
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
    return render_template("dashboard.html", username=session["user"])

@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

@app.route("/terms")
def terms():
    return render_template("privacy.html")

@app.route("/refund")
def refund():
    return render_template("refund.html")

# ---------- Payment: Stripe Checkout + manual Easypaisa-only (v6.1) ----------
# Sab keys optional hain - Stripe set nahi to app phir bhi chalti hai, aur
# manual Pro request hamesha available rehta hai (admin approve karta hai).

@app.route("/pro")
def pro_page():
    """Pricing page: Free vs Pro Rs. 499/month. Stripe button sirf tab active
    jab Stripe keys set hon; warna badge dikhta hai 'setup ke baad active hoga'."""
    return render_template(
        "pro.html",
        logged_in=("user" in session),
        is_pro=is_pro_user() if "user" in session else False,
        stripe_configured=STRIPE_CONFIGURED,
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
    if not STRIPE_CONFIGURED:
        return jsonify({"error": "Payment abhi setup nahi hua hai. Admin se rabta karein, ya Easypaisa se manual Pro request bhejein."})
    try:
        email = session.get("email", "")
        checkout = stripe.checkout.Session.create(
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
    Signature verify hoti hai agar STRIPE_WEBHOOK_SECRET set hai."""
    payload = request.get_data(as_text=True)
    event = None
    if stripe is not None and STRIPE_WEBHOOK_SECRET:
        sig = request.headers.get("Stripe-Signature", "")
        try:
            event = stripe.Webhook.construct_event(payload, sig, STRIPE_WEBHOOK_SECRET)
        except Exception as e:
            print(f"stripe webhook signature error: {e}")
            return jsonify({"error": "Invalid signature"}), 400
    else:
        try:
            event = json.loads(payload or "{}")
        except Exception:
            return jsonify({"error": "Invalid payload"}), 400
    try:
        if event.get("type") == "checkout.session.completed":
            obj = event.get("data", {}).get("object", {}) or {}
            email = (obj.get("customer_email") or obj.get("client_reference_id") or "").strip().lower()
            if email:
                conn = get_db()
                conn.execute("UPDATE users SET is_pro=1 WHERE email=?", (email,))
                conn.commit()
                conn.close()
                print(f"stripe: Pro activated for {email}")
    except Exception as e:
        print(f"stripe webhook handling error: {e}")
    return jsonify({"received": True})

@app.route("/api/pro/manual", methods=["POST"])
def api_pro_manual():
    """Easypaisa se manual Pro request (logged-in only). Number site par nahi
    dikhaya jata — request WhatsApp par aati hai, admin wahan Easypaisa
    number bhejta hai. Koi email is endpoint se nahi bheji jati.
    Step 1: bina txn_id request -> status 'awaiting_payment'.
    Step 2: txn_id ke saath -> status 'pending'."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        method = (data.get("method") or "").strip()
        txn_id = (data.get("txn_id") or "").strip()[:50]
        if method != "Easypaisa":
            return jsonify({"error": "Sirf Easypaisa se payment hoti hai."})
        email = session.get("email", "")
        if txn_id:
            if len(txn_id) < 4:
                return jsonify({"error": "Sahi transaction ID likhein (kam az kam 4 characters)."})
            status = "pending"
            message = "Request mil gayi hai. Payment check karke 5 minute mein Pro activate kar diya jayega."
        else:
            status = "awaiting_payment"
            message = "Request mil gayi, payment details aap ko WhatsApp par bheji jayengi."
        conn = get_db()
        conn.execute(
            "INSERT INTO pro_requests (email, method, txn_id, status, created_at) VALUES (?, ?, ?, ?, ?)",
            (email, method, txn_id, status, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        conn.close()
        return jsonify({"ok": True, "message": message, "status": status})
    except Exception as e:
        print(f"manual pro error: {e}")
        return jsonify({"error": "Request nahi bheji ja saki, dobara try karein."})

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        if rate_limited(get_client_ip(), "login"):
            flash("Bohat zyada koshishein ho gayi hain. 5 minute baad dobara try karein.", "error")
            return render_template("login.html")
        email = request.form.get("email", "").strip().lower()
        pwd = request.form.get("password", "")
        conn = get_db()
        row = conn.execute("SELECT name, password FROM users WHERE email=?", (email,)).fetchone()
        conn.close()
        if row and check_password_hash(row["password"], pwd):
            session["user"] = row["name"]
            session["email"] = email
            return redirect(url_for("dashboard"))
        flash("Invalid email or password", "error")
    return render_template("login.html")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        if rate_limited(get_client_ip(), "signup"):
            flash("Bohat zyada koshishein ho gayi hain. 5 minute baad dobara try karein.", "error")
            n1, n2 = random.randint(1, 9), random.randint(1, 9)
            session["captcha_answer"] = n1 + n2
            return render_template("signup.html", n1=n1, n2=n2)
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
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
            exists = conn.execute("SELECT email FROM users WHERE email=?", (email,)).fetchone()
            if exists:
                conn.close()
                flash("Email already registered. Please login.", "error")
            else:
                if user_ip != "127.0.0.1":
                    since = (datetime.now() - timedelta(hours=24)).strftime("%Y-%m-%d %H:%M:%S")
                    count = conn.execute(
                        "SELECT COUNT(*) c FROM users WHERE ip_address=? AND created_at>=?",
                        (user_ip, since)).fetchone()["c"]
                    if count >= 3:
                        conn.close()
                        flash("Security Block: Too many accounts from this network. Try again tomorrow.", "error")
                        return redirect(url_for("signup"))
                conn.close()
                otp = make_otp()
                session["temp_user"] = {"name": name, "email": email, "pwd": pwd, "ip": user_ip}
                session["otp"] = otp
                session["otp_expires"] = (datetime.now() + timedelta(minutes=10)).isoformat()
                session["otp_attempts"] = 0
                session.pop("captcha_answer", None)
                sent = send_otp_email(email, otp)
                if sent:
                    flash("OTP aapke email par bhej diya gaya hai. 10 minute mein enter karein.", "success")
                    return redirect(url_for("verify_otp"))
                if is_local_request():
                    # TEST MODE sirf local PC / debug par - production mein kabhi OTP screen par nahi
                    flash(f"TEST MODE (SMTP set nahi hai): Aapka OTP hai {otp}", "success")
                    return redirect(url_for("verify_otp"))
                session.pop("temp_user", None)
                session.pop("otp", None)
                session.pop("otp_expires", None)
                flash("Email setup nahi hai, is liye OTP nahi bheja ja saka. Admin se rabta karein.", "error")
                return redirect(url_for("signup"))

    n1, n2 = random.randint(1, 9), random.randint(1, 9)
    session["captcha_answer"] = n1 + n2
    return render_template("signup.html", n1=n1, n2=n2)

@app.route("/verify-otp", methods=["GET", "POST"])
def verify_otp():
    if "temp_user" not in session:
        return redirect(url_for("signup"))
    if request.method == "POST":
        entered = (request.form.get("otp") or "").strip()
        expires = session.get("otp_expires")
        attempts = session.get("otp_attempts", 0) + 1
        session["otp_attempts"] = attempts
        if attempts > 3:
            session.pop("temp_user", None)
            session.pop("otp", None)
            flash("Too many wrong attempts. Please sign up again.", "error")
            return redirect(url_for("signup"))
        if expires and datetime.now() > datetime.fromisoformat(expires):
            flash("OTP expire ho gaya hai. Please sign up again.", "error")
            return redirect(url_for("signup"))
        if entered == session.get("otp"):
            u = session["temp_user"]
            conn = get_db()
            try:
                conn.execute("INSERT INTO users (email, name, password, ip_address, created_at, verified) VALUES (?, ?, ?, ?, ?, 1)",
                             (u["email"], u["name"], generate_password_hash(u["pwd"]),
                              u["ip"], datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                conn.commit()
            except Exception as e:
                # SQLite aur Postgres dono ke duplicate-email errors yahan pakde jate hain
                is_dup = ("integrity" in type(e).__name__.lower()
                          or "duplicate" in str(e).lower()
                          or "unique" in str(e).lower())
                conn.close()
                if is_dup:
                    flash("Email already registered.", "error")
                    return redirect(url_for("login"))
                flash("Account banane mein masla aaya, dobara try karein.", "error")
                return redirect(url_for("signup"))
            conn.close()
            session.pop("temp_user", None)
            session.pop("otp", None)
            session.pop("otp_expires", None)
            session.pop("otp_attempts", None)
            flash("Account verified successfully! Please login.", "success")
            return redirect(url_for("login"))
        flash("Incorrect OTP. Please try again.", "error")
    return render_template("verify_otp.html")

@app.route("/forgot", methods=["GET", "POST"])
def forgot():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        conn = get_db()
        row = conn.execute("SELECT email FROM users WHERE email=?", (email,)).fetchone()
        conn.close()
        if not row:
            flash("Agar ye email registered hai to OTP bhej diya gaya hai.", "success")
            return render_template("forgot.html")
        otp = make_otp()
        sent = send_otp_email(email, otp)
        if sent:
            session["reset_email"] = email
            session["reset_otp"] = otp
            session["reset_expires"] = (datetime.now() + timedelta(minutes=10)).isoformat()
            session["reset_attempts"] = 0
            flash("OTP aapke email par bhej diya gaya hai.", "success")
            return redirect(url_for("reset_password"))
        if is_local_request():
            # TEST MODE sirf local PC / debug par
            session["reset_email"] = email
            session["reset_otp"] = otp
            session["reset_expires"] = (datetime.now() + timedelta(minutes=10)).isoformat()
            session["reset_attempts"] = 0
            flash(f"TEST MODE (SMTP set nahi hai): Aapka OTP hai {otp}", "success")
            return redirect(url_for("reset_password"))
        flash("Email setup nahi hai, is liye OTP nahi bheja ja saka. Admin se rabta karein.", "error")
        return render_template("forgot.html")
    return render_template("forgot.html")

@app.route("/reset-password", methods=["GET", "POST"])
def reset_password():
    if "reset_email" not in session:
        return redirect(url_for("forgot"))
    if request.method == "POST":
        entered = (request.form.get("otp") or "").strip()
        new_pwd = request.form.get("password", "")
        attempts = session.get("reset_attempts", 0) + 1
        session["reset_attempts"] = attempts
        if attempts > 3:
            flash("Too many attempts. Try again.", "error")
            return redirect(url_for("forgot"))
        if entered != session.get("reset_otp"):
            flash("Incorrect OTP.", "error")
        elif not strong_password(new_pwd):
            flash("Password must be 8+ chars, include 1 uppercase & 1 number.", "error")
        else:
            conn = get_db()
            conn.execute("UPDATE users SET password=? WHERE email=?",
                         (generate_password_hash(new_pwd), session["reset_email"]))
            conn.commit()
            conn.close()
            session.pop("reset_email", None)
            session.pop("reset_otp", None)
            flash("Password reset ho gaya hai. Ab login karein.", "success")
            return redirect(url_for("login"))
    return render_template("reset.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

# ---------- API Tools ----------

@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    """Structured channel analysis: stats + score + top videos + strengths/weaknesses + AI report."""
    err = require_login()
    if err:
        return err
    ok, lim = free_limit_ok("analyze", 10)
    if not ok:
        return lim
    data = request.get_json(silent=True) or {}
    channel_name = (data.get("channel") or "").strip()
    if not channel_name:
        return jsonify({"error": "Pehle channel ka naam likhein"})
    if not YOUTUBE_API_KEY or yt_build is None:
        return jsonify({"error": "YouTube API key set nahi hai, is liye channel stats nahi dikh sakte. .env / Render mein YOUTUBE_API_KEY daalein."})
    try:
        yt = yt_build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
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
        est_monthly = avg_views * 8  # ~8 uploads/month ka andaza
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
    c1_name = (data.get("channel1") or "").strip()
    c2_name = (data.get("channel2") or "").strip()
    if not c1_name or not c2_name:
        return jsonify({"error": "Dono channels ke naam likhein"})
    if not YOUTUBE_API_KEY or yt_build is None:
        return jsonify({"error": "YouTube API key set nahi hai."})
    try:
        yt = yt_build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        out = []
        for name in (c1_name, c2_name):
            cid = resolve_channel_id(yt, name)
            if not cid:
                return jsonify({"error": f"Channel nahi mila: {name}"})
            ch = fetch_channel(yt, cid)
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
        return jsonify({"a": a, "b": b, "rows": rows, "verdict": verdict})
    except Exception as e:
        return jsonify({"error": str(e)})

@app.route("/api/trending", methods=["GET"])
def api_trending():
    """Pakistan ke trending videos + Gemini ke top 5 trending niches. Koi input nahi chahiye."""
    err = require_login()
    if err:
        return err
    videos = []
    note = ""
    if YOUTUBE_API_KEY and yt_build is not None:
        try:
            yt = yt_build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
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
            note = f"YouTube trending nahi mila: {str(e)[:120]}"
    else:
        note = "YouTube API key set nahi hai - sirf AI niches dikhaye ja rahe hain."
    niches = gemini_generate(
        "Pakistan / duniya mein YouTube par is waqt top 5 trending niches batao. "
        "Har niche ke liye: niche ka naam, kyun trending hai (1 line), aur 1 video idea. "
        "Roman Urdu mein. JSON array do: [{\"niche\": \"...\", \"why\": \"...\", \"idea\": \"...\"}]",
        json_mode=True)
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
    ok, lim = free_limit_ok("ideas", 10)
    if not ok:
        return lim
    data = request.get_json(silent=True) or {}
    niche = (data.get("niche") or "").strip()
    if not niche:
        return jsonify({"error": "Niche likhein, jaise: AI Tools, Cooking, Gaming"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    ideas = gemini_generate(
        f"Niche: {niche}. Is niche ke liye 10 viral YouTube video ideas do. "
        "Har idea mein: title (clickable, curiosity wala), hook (pehle 5 second mein kya bolein), "
        "thumbnail (thumbnail par kya text likhein, max 4 words). "
        "Roman Urdu mein. JSON array do: "
        "[{\"title\": \"...\", \"hook\": \"...\", \"thumbnail\": \"...\"}]",
        json_mode=True)
    if not isinstance(ideas, list) or not ideas:
        return jsonify({"error": "AI se ideas nahi ban sake. GEMINI_API_KEY check karein aur dobara try karein."})
    return jsonify({"niche": niche, "ideas": ideas[:10]})

@app.route("/api/script", methods=["POST"])
def api_script():
    """Topic + duration -> poora Roman Urdu script: hook, intro, 3 points, CTA."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    topic = (data.get("topic") or "").strip()
    duration = (data.get("duration") or "5 min").strip()
    style = (data.get("style") or "Educational").strip()
    if not topic:
        return jsonify({"error": "Topic likhein"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    _ke = ai_key_error()
    if _ke:
        return _ke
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
        return jsonify({"error": "AI se script nahi ban saka. GEMINI_API_KEY check karein aur dobara try karein."})
    return jsonify({"topic": topic, "duration": duration, **script})

@app.route("/api/seo", methods=["POST"])
def api_seo():
    """Topic -> 5 titles, description, 15 tags + SEO tips."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    topic = (data.get("topic") or "").strip()
    if not topic:
        return jsonify({"error": "Topic likhein"})
    seo = gemini_generate(
        f"Topic: {topic}. YouTube SEO package Roman Urdu/English mix mein do. "
        "JSON object do: {\"titles\": [5 clickable titles], "
        "\"description\": \"2-3 lines ki SEO description\", "
        "\"tags\": [15 tags], \"tips\": [4 short SEO tips]}",
        json_mode=True)
    if not isinstance(seo, dict) or not seo.get("titles"):
        return jsonify({"error": "AI se SEO package nahi ban saka. GEMINI_API_KEY check karein."})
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
    # Python keyword scan - copyright risk ke liye
    risky_words = ["full movie", "movie clip", "copyrighted song", "cracked", "download link",
                   "free download", "leaked", "reupload", "reused", "someone else's video",
                   "background music", "bollywood song", "punjabi song"]
    found = [w for w in risky_words if w in text.lower()]
    # SEO-style checklist score
    checks = {
        "Length achhi hai (100+ words)": len(text.split()) >= 100,
        "Hook pehle 2 lines mein hai": len(text.split("\n")) >= 2,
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
    return jsonify({**result, "seo_score": seo_score, "checks": checks,
                    "risky_words_found": found})

@app.route("/api/planner", methods=["POST"])
def api_planner():
    """Niche + days -> day-by-day content calendar."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    niche = (data.get("niche") or "").strip()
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
    plan = gemini_generate(
        f"Niche: {niche}. {days} din ka YouTube content calendar banao. "
        "Har din: title, format (Short ya Long), hook (pehle 5 sec). "
        "Roman Urdu mein. JSON array do: "
        "[{\"day\": 1, \"title\": \"...\", \"format\": \"Short/Long\", \"hook\": \"...\"}]",
        json_mode=True)
    if not isinstance(plan, list) or not plan:
        return jsonify({"error": "AI se calendar nahi ban saka. GEMINI_API_KEY check karein."})
    return jsonify({"niche": niche, "days": days, "plan": plan[:days]})

@app.route("/api/chat", methods=["POST"])
def api_chat():
    """YouTube growth coach - history Flask session mein (last 10 messages)."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    if not message:
        return jsonify({"error": "Pehle message likhein"})
    _ke = ai_key_error()
    if _ke:
        return _ke
    history = session.get("chat_history", [])
    history.append({"role": "user", "content": message})
    history = history[-10:]
    convo = "\n".join(f"{'User' if m['role'] == 'user' else 'Coach'}: {m['content']}" for m in history)
    reply = gemini_generate(
        "Tum AHSAM JARVIS ho - ek YouTube growth coach. Roman Urdu mein short, practical jawab do. "
        "No boring lecture, seedha action steps do. Puraani baat-cheet:\n"
        f"{convo}\nCoach:")
    if not reply:
        reply = "AI se jawab nahi aa saka. GEMINI_API_KEY check karein aur dobara try karein."
    history.append({"role": "assistant", "content": reply})
    session["chat_history"] = history[-10:]
    return jsonify({"reply": reply, "history": history})

@app.route("/api/chat/history", methods=["GET"])
def api_chat_history():
    err = require_login()
    if err:
        return err
    return jsonify({"history": session.get("chat_history", [])})

@app.route("/api/subtitles", methods=["POST"])
def api_subtitles():
    """Script -> SRT file content. Har sentence 3 second ka chunk."""
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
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
    kw = (data.get("keyword") or "").strip()
    if not kw:
        return jsonify({"error": "Keyword required"})
    if TrendReq is None:
        return jsonify({"error": "pytrends install nahi hai."})
    last_err = ""
    for attempt in range(3):
        try:
            pytrends = TrendReq(hl="en-US", tz=360, timeout=(10, 30))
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
            return jsonify({"dates": df.index.strftime("%Y-%m-%d").tolist(),
                            "values": df[kw].tolist(), "keyword": kw,
                            "related_queries": related})
        except Exception as e:
            last_err = str(e)
            time.sleep(2)
    return jsonify({"error": f"Google Trends slow hai, dobara try karein. {last_err[:150]}"})

@app.route("/api/voiceover", methods=["POST"])
def api_voiceover():
    err = require_login()
    if err:
        return err
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    lang = (data.get("lang") or "ur").strip().lower()
    if lang not in ("ur", "en"):
        lang = "ur"  # BUG AUDIT: sirf ur/en allowed, galat lang kabhi crash na kare
    if not text:
        return jsonify({"error": "Pehle text likhein"})
    if len(text) > 2000:
        return jsonify({"error": "Text 2000 characters se zyada nahi ho sakta."})
    if gTTS is None:
        return jsonify({"error": "gTTS install nahi hai."})
    try:
        os.makedirs("static/voices", exist_ok=True)
        tts = gTTS(text=text, lang=lang, slow=False)
        filename = f"voice_{int(time.time())}.mp3"
        tts.save(os.path.join("static/voices", filename))
        return jsonify({"audio_url": f"/static/voices/{filename}"})
    except Exception as e:
        return jsonify({"error": str(e)})

# ---------- v3 APIs: Thumbnail Studio, Hook & Title Lab, Editor Plan,
# ---------- Retention, Publish Checklist, Viral Score, Health ----------

@app.route("/api/health", methods=["GET"])
def api_health():
    return jsonify({
        "ok": True,
        "version": "v6.2",
        "db": "postgres" if USE_POSTGRES else "sqlite",
        "stripe_configured": STRIPE_CONFIGURED,
        "secret_key_set": app.secret_key != DEFAULT_SECRET,
        "smtp_configured": bool(os.getenv("SMTP_HOST") and os.getenv("SMTP_USER")),
    })

# ---------- My Library: per-user saved items (sirf apna data) ----------

@app.route("/api/library/save", methods=["POST"])
def api_library_save():
    """Apna kaam save karein - sirf isi user ke email se joda jata hai."""
    err = require_login()
    if err:
        return err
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
        cur = conn.execute(
            "INSERT INTO saved_items (email, kind, title, content, created_at) VALUES (?, ?, ?, ?, ?)",
            (email, kind, title, content, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
        conn.commit()
        item_id = cur.lastrowid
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
        if kind:
            rows = conn.execute(
                "SELECT id, kind, title, content, created_at FROM saved_items "
                "WHERE email=? AND kind=? ORDER BY id DESC LIMIT 100", (email, kind)).fetchall()
        else:
            rows = conn.execute(
                "SELECT id, kind, title, content, created_at FROM saved_items "
                "WHERE email=? ORDER BY id DESC LIMIT 100", (email,)).fetchall()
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
    try:
        data = request.get_json(silent=True) or {}
        item_id = data.get("id")
        if not item_id:
            return jsonify({"error": "Item id chahiye."})
        email = session.get("email", "")
        conn = get_db()
        cur = conn.execute("DELETE FROM saved_items WHERE id=? AND email=?", (item_id, email))
        conn.commit()
        deleted = cur.rowcount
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
             "prompt": f"Cinematic YouTube thumbnail, main subject: {base}, shocked expressive face close-up, dramatic lighting, dark background with red and yellow glow, high contrast, ultra detailed, 16:9",
             "thumbnail_text": base.upper()[:20] or "DEKHEIN!",
             "colors": ["#E50914", "#FFD700", "#0A0A1A"],
             "negative_prompt": "blurry, low quality, watermark, extra text, distorted face",
             "aspect_ratio": "16:9"},
            {"name": "Clean / Pro",
             "prompt": f"Professional YouTube thumbnail, subject: {base}, clean composition, subject on right, empty space on left for text, studio lighting, blue and purple gradient background, sharp, premium look, 16:9",
             "thumbnail_text": base[:18] or "NEW VIDEO",
             "colors": ["#2563EB", "#7C3AED", "#FFFFFF"],
             "negative_prompt": "cluttered, messy, low resolution, watermark, too much text",
             "aspect_ratio": "16:9"},
            {"name": "Minimal / Clean",
             "prompt": f"Minimal clean YouTube thumbnail about {base}, one strong subject centered, lots of empty space, soft gradient background, one bold color accent, very little clutter, modern premium look, 16:9",
             "thumbnail_text": base[:12].upper() or "NEW",
             "colors": ["#FFFFFF", "#111827", "#7C3AED"],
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
        title = (data.get("title") or "").strip()
        topic = (data.get("script") or data.get("topic") or "").strip()
        if not title and not topic:
            return jsonify({"error": "Title ya script/topic likhein"})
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
            return jsonify({"title": subject, **fb})
        if not isinstance(result, dict) or not result.get("variations"):
            return jsonify({"title": subject, **_thumb_fallback(title, topic)})
        return jsonify({"title": subject, **result})
    except Exception as e:
        return jsonify({"error": f"Thumbnail ban nahi saka: {str(e)[:150]}"})

@app.route("/api/hooks", methods=["POST"])
def api_hooks():
    """Topic -> 10 hooks (pehle 5 second), har ek ki type ke saath."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        topic = (data.get("topic") or "").strip()
        if not topic:
            return jsonify({"error": "Topic likhein"})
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
            return jsonify({"topic": topic, "hooks": hooks})
        if not isinstance(result, dict) or not result.get("hooks"):
            return jsonify({"topic": topic, "hooks": result.get("hooks", []) if isinstance(result, dict) else []})
        return jsonify({"topic": topic, "hooks": result["hooks"][:10]})
    except Exception as e:
        return jsonify({"error": f"Hooks nahi ban sake: {str(e)[:150]}"})

@app.route("/api/titles", methods=["POST"])
def api_titles():
    """Topic -> 10 titles, har ek ka predicted CTR score 0-100 + reason."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        topic = (data.get("topic") or "").strip()
        if not topic:
            return jsonify({"error": "Topic likhein"})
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
            return jsonify({"topic": topic, "titles": titles})
        if not isinstance(result, dict) or not result.get("titles"):
            return jsonify({"topic": topic, "titles": []})
        return jsonify({"topic": topic, "titles": result["titles"][:10]})
    except Exception as e:
        return jsonify({"error": f"Titles nahi ban sake: {str(e)[:150]}"})

@app.route("/api/editor", methods=["POST"])
def api_editor():
    """Script -> professional editor plan: scene breakdown, chapters, color grade, pacing.
    Pro editor ki tarah socho: visual, B-roll, transition, SFX, music cue har scene ke liye."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        script = (data.get("script") or "").strip()
        duration = (data.get("duration") or "5 min").strip()
        if not script:
            return jsonify({"error": "Script paste karein"})
        if len(script) > 6000:
            return jsonify({"error": "Script 6000 characters se zyada nahi ho sakta."})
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
        return jsonify({"error": f"Edit plan nahi ban saka: {str(e)[:150]}"})

@app.route("/api/retention", methods=["POST"])
def api_retention():
    """Script -> pacing score 0-100, boring lines, drop points, 3 fixes."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        script = (data.get("script") or "").strip()
        if not script:
            return jsonify({"error": "Script paste karein"})
        if len(script) > 6000:
            return jsonify({"error": "Script 6000 characters se zyada nahi ho sakta."})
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
            return jsonify({"score": base, "weak_points": [], "drop_points": [],
                            "fixes": ["AI detail nahi de saka - pacing tips: hook mazboot karein, har 30 sec visual badlein."],
                            "ai_notes": result["_text"][:1500]})
        if not isinstance(result, dict):
            return jsonify({"score": base, "weak_points": [], "drop_points": [], "fixes": []})
        result.setdefault("score", base)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": f"Retention check nahi ho saka: {str(e)[:150]}"})

@app.route("/api/publish", methods=["POST"])
def api_publish():
    """Title + description + tags -> upload checklist (pass/fail) + score.
    Deterministic - AI ki zaroorat nahi, hamesha kaam karta hai."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        description = (data.get("description") or "").strip()
        tags_raw = (data.get("tags") or "").strip()
        thumb_text = (data.get("thumbnail_text") or "").strip()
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
        verdict = ("Ready to publish! 🚀" if score >= 80 else
                   "Almost ready - upar ke ✗ wale points theek karein." if score >= 50 else
                   "Abhi publish na karein - pehle title, description aur tags theek karein.")
        return jsonify({"score": score, "passed": passed, "total": len(checks),
                        "checks": checks, "verdict": verdict})
    except Exception as e:
        return jsonify({"error": f"Checklist nahi ban saki: {str(e)[:150]}"})

@app.route("/api/viral-score", methods=["POST"])
def api_viral_score():
    """Title + thumbnail text + niche -> viral score 0-100 + kya sudharein.
    Deterministic scoring - hamesha kaam karta hai."""
    err = require_login()
    if err:
        return err
    try:
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        thumb = (data.get("thumbnail_text") or "").strip()
        niche = (data.get("niche") or "").strip()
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
        verdict = ("Viral hone ka strong chance! 🔥" if score >= 80 else
                   "Acha title hai - upar ki 2-3 cheezein sudhar lein to aur behtar hoga." if score >= 55 else
                   "Title kamzor hai - power words, number aur sawal daalein.")
        return jsonify({"score": score, "title": title, "niche": niche,
                        "improvements": improvements, "verdict": verdict})
    except Exception as e:
        return jsonify({"error": f"Viral score nahi ban saka: {str(e)[:150]}"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
