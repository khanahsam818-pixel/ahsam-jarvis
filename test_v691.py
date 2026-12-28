"""AHSAM JARVIS v6.9.1 — full function test (local, temp DB, koi live data nahi).
Chalane ka tareeqa:  python3 test_v69.py
AI/YouTube/email ko test doubles se badla gaya hai taake har function ka
asal code path chale; live keys ke saath asal jawab alag se check hoga.
Har check PASS/FAIL print hota hai; aakhir mein summary + exit code."""
import os, re, sys, tempfile, json
os.environ.setdefault("SECRET_KEY", "test-secret-key-for-local-tests-only-123456")
os.environ["FLASK_DEBUG"] = "1"
os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(prefix="jarvis69-"), "test.db")
os.environ["ADMIN_EMAILS"] = "admin@test.local"
for k in ("GEMINI_API_KEY", "YOUTUBE_API_KEY", "DATABASE_URL",
          "STRIPE_SECRET_KEY", "STRIPE_PRICE_ID", "STRIPE_WEBHOOK_SECRET"):
    os.environ[k] = ""
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import app as A  # noqa: E402

RESULTS = []
def check(name, cond, extra=""):
    RESULTS.append((name, bool(cond), extra))
    print(("PASS " if cond else "FAIL ") + name + (f" — {extra}" if extra and not cond else ""))

# ---- test doubles (AI / YouTube / email / voice) ----
OTPS = {}
A.send_otp_email = lambda to, otp: OTPS.update({to: otp}) or True
A.send_email = lambda *a, **k: True
A.GEMINI_API_KEY = "test-double"
A.YOUTUBE_API_KEY = "test-double"
def fake_gemini(prompt, json_mode=False):
    if "viral YouTube video ideas" in prompt:
        return [{"title": "Idea Hairan", "hook": "hook", "thumbnail": "HAIRAN"}]
    if "content calendar" in prompt:
        return [{"day": 1, "title": "Day One Video", "format": "Long", "hook": "hook"}]
    if "poora YouTube video script" in prompt:
        return {"hook": "hook", "intro": "intro",
                "points": [{"title": "P1", "script": "s1"}],
                "cta": "subscribe", "full_script": "Hook. Intro. Point. CTA."}
    if json_mode:
        return {"titles": [{"title": "Test Title Hairan Kar Dega", "ctr": 88, "reason": "curiosity"}],
                           "variations": [{"name": "Bold", "prompt": "bold thumbnail prompt",
                                           "thumbnail_text": "HAIRAN!", "colors": ["#000", "#f2c14e", "#fff"],
                                           "negative_prompt": "blurry", "aspect_ratio": "16:9"}],
                           "copy_prompt": "bold prompt",
                           "hooks": ["Hook one hairan karega", "Hook two"],
                           "ideas": [{"title": "Idea 1", "hook": "h", "thumbnail_text": "T"}]}
    return "Test AI jawab: Roman Urdu mein saaf analysis. Score acha hai, pehle 30 second sudharein."
A.gemini_generate = fake_gemini
A.yt_build = lambda *a, **k: object()
A.resolve_channel_id = lambda yt, q: "UCtest123"
A.fetch_channel = lambda yt, cid: {"name": "Test Channel", "subs": 50000, "views": 2000000,
                                   "videos": 120, "id": cid, "handle": "@test"}
A.fetch_top_videos = lambda yt, cid, max_results=5: [
    {"title": "Top Video", "views": 90000, "id": "v1"}]
class FakeTTS:
    def __init__(self, *a, **k): pass
    def save(self, path):
        with open(path, "wb") as f: f.write(b"ID3-fake-mp3-bytes")
A.gTTS = FakeTTS
class _Dates:
    def tolist(self): return ["2026-12-01", "2026-12-08"]
class _Idx:
    def strftime(self, fmt): return _Dates()
class _Col:
    def tolist(self): return [40, 65]
class _DF:
    empty = False
    index = _Idx()
    def __getitem__(self, k): return _Col()
class FakeTrendReq:
    def __init__(self, *a, **k): pass
    def build_payload(self, *a, **k): pass
    def interest_over_time(self): return _DF()
    def related_queries(self): return {}
A.TrendReq = FakeTrendReq

c = A.app.test_client()
def csrf(client):
    with client.session_transaction() as s:
        return s.get("csrf_token", "")
def body(r): return r.get_data(as_text=True)

# ---- public pages ----
PAGES = ["/", "/pricing", "/sample-report", "/tools/analyzer", "/tools/thumbnail",
         "/tools/titles", "/about", "/pro", "/privacy", "/terms", "/refund",
         "/login", "/signup", "/forgot", "/pro/success", "/sitemap.xml", "/robots.txt"]
for path in PAGES:
    r = c.get(path)
    check(f"GET {path} 200", r.status_code == 200, str(r.status_code))
home = body(c.get("/"))
check("home Option1 heading", "Know why" in home and "don't grow." in home)
check("home sample saaf likha", "SAMPLE REPORT" in home and "example hain" in home)
check("home nav Product/Sample/Pricing/Login/Start Free",
      all(x in home for x in ("Product", "Sample Report", "Pricing", "Login", "Start Free")))
check("home theme.css", "/static/theme.css" in home)
pricing = body(c.get("/pricing"))
for s in ("$60", "$362", "$723", "$36", "$217", "$434",
          "Rs. 10,000", "Rs. 60,000", "Rs. 120,000", "40% OFF", "First 50"):
    check(f"pricing mein {s}", s in pricing)
sample = body(c.get("/sample-report"))
check("sample page saaf SAMPLE + jhoota review nahi",
      "SAMPLE REPORT" in sample and "kisi asal channel" in sample
      and "482K" not in sample and "Tech Explained" not in sample)
pro = body(c.get("/pro?plan=six_month"))
check("pro 3 steps ek screen", all(x in pro for x in
      ("Plan choose karein", "Transaction ID likhein", "Status yahin dekhein")))
check("pro plan preselect six_month", 'value="six_month" checked' in pro)
check("pro amount Rs. 60,000", "Rs. 60,000" in pro)
r = c.get("/api/health"); check("health v6.9.1", r.get_json() == {"ok": True, "version": "v6.9.1"})
check("sitemap pricing+sample", "/pricing" in body(c.get("/sitemap.xml"))
      and "/sample-report" in body(c.get("/sitemap.xml")))
check("theme.css static 200", c.get("/static/theme.css").status_code == 200)
check("favicon static 200", c.get("/static/favicon.svg").status_code == 200)

# ---- public APIs ----
r = c.post("/api/public/analyze", json={"channel": "@test"})
check("public analyze", r.status_code == 200 and (r.get_json() or {}).get("score") is not None, body(r)[:200])
r = c.post("/api/public/thumbnail", json={"title": "Meri Video"})
check("public thumbnail", r.status_code == 200 and bool((r.get_json() or {}).get("variations")), body(r)[:200])
r = c.post("/api/public/titles", json={"topic": "history"})
check("public titles", r.status_code == 200 and bool((r.get_json() or {}).get("titles")), body(r)[:200])
r = c.get("/api/public-trending")
check("public trending", r.status_code == 200 and bool((r.get_json() or {}).get("niches")))
r = c.post("/api/create-checkout", json={})
check("checkout logged-out 401", r.status_code == 401)
r = c.post("/api/stripe-webhook", data="{}")
check("stripe webhook unsigned 503 (safe)", r.status_code == 503)
check("dashboard logged-out login redirect", c.get("/dashboard").status_code in (301, 302))
check("pro/request logged-out redirect", c.get("/pro/request").status_code in (301, 302))
check("pro/status logged-out 401", c.get("/api/pro/status").status_code == 401)

# ---- signup -> OTP -> login (trial) ----
c.get("/signup")
with c.session_transaction() as s:
    captcha = s.get("captcha_answer")
r = c.post("/signup", data={"name": "Test User", "email": "user@test.local",
                            "password": "TestPass1", "captcha": str(captcha),
                            "csrf_token": csrf(c)})
check("signup OTP step", r.status_code in (301, 302) and "user@test.local" in OTPS, body(r)[:200])
c.get("/verify-otp")
r = c.post("/verify-otp", data={"otp": OTPS.get("user@test.local", ""),
                                "csrf_token": csrf(c)})
check("OTP verify -> login", r.status_code in (301, 302), str(r.status_code))
c.get("/login")
r = c.post("/login", data={"email": "user@test.local", "password": "TestPass1",
                           "csrf_token": csrf(c)})
check("login after OTP", r.status_code in (301, 302), str(r.status_code))
r = c.get("/dashboard")
check("dashboard 200 + Black Gold + v6.9",
      r.status_code == 200 and "/static/theme.css" in body(r) and "v6.9.1" in body(r))
check("dashboard trial/usage dikhta", "trial" in body(r).lower())
H = {"X-CSRF-Token": csrf(c)}
r = c.get("/api/usage"); check("usage API", r.status_code == 200 and "limit" in (r.get_json() or {}))

# ---- dashboard tools (har ek asal run, test doubles ke saath) ----
TOOLS = [
    ("analyze", "/api/analyze", {"channel": "@test"}),
    ("compare", "/api/compare", {"channel1": "@a", "channel2": "@b"}),
    ("ideas", "/api/ideas", {"niche": "history"}),
    ("script", "/api/script", {"title": "Test Video", "topic": "history"}),
    ("seo", "/api/seo", {"title": "Test Video", "topic": "history"}),
    ("check", "/api/check", {"text": "Aap hairan honge? " + "ye script hai subscribe karein. " * 20}),
    ("planner", "/api/planner", {"niche": "history"}),
    ("chat", "/api/chat", {"message": "growth kaise ho?"}),
    ("subtitles", "/api/subtitles", {"text": "Pehli line hai. Doosri line hai."}),
    ("trends", "/api/trends", {"keyword": "history"}),
    ("thumbnail", "/api/thumbnail", {"title": "Meri Video"}),
    ("hooks", "/api/hooks", {"title": "Meri Video", "topic": "history"}),
    ("titles", "/api/titles", {"topic": "history"}),
    ("editor", "/api/editor", {"script": "Hook. Point one. CTA."}),
    ("retention", "/api/retention", {"script": "Hook line. " * 20}),
    ("publish", "/api/publish", {"title": "Test Video Hairan Kar Dega", "description": "x" * 120,
                                 "tags": "a,b,c", "thumbnail_text": "HAIRAN"}),
    ("viral-score", "/api/viral-score", {"title": "7 Raaz Jo Hairan Kar Dein?", "niche": "history",
                                         "thumbnail_text": "7 RAAZ"}),
]
for name, path, payload in TOOLS:
    r = c.post(path, json=payload, headers=H)
    ok = r.status_code == 200 and not (r.get_json(silent=True) or {}).get("error")
    check(f"tool {name}", ok, f"{r.status_code} {body(r)[:160]}")
r = c.get("/api/trending"); check("tool trending", r.status_code == 200, body(r)[:160])
r = c.get("/api/chat/history"); check("chat history", r.status_code == 200)
r = c.post("/api/voiceover", json={"text": "Assalam o alaikum, ye test voice hai.", "lang": "ur"}, headers=H)
check("tool voiceover (Pro trial)", r.status_code == 200, f"{r.status_code} {body(r)[:160]}")

# library save/list/delete
r = c.post("/api/library/save", json={"kind": "idea", "title": "Mera Idea", "content": "detail"}, headers=H)
check("library save", r.status_code == 200 and not (r.get_json() or {}).get("error"), body(r)[:160])
r = c.get("/api/library/list")
items = (r.get_json() or {}).get("items") or (r.get_json() or {}).get("saved") or []
check("library list", r.status_code == 200 and len(items) >= 1, body(r)[:200])
if items:
    r = c.post("/api/library/delete", json={"id": items[0].get("id")}, headers=H)
    check("library delete", r.status_code == 200 and not (r.get_json() or {}).get("error"), body(r)[:160])

# ---- purchasing 3-step flow ----
r = c.get("/api/pro/status")
check("pro status trial", r.status_code == 200 and (r.get_json() or {}).get("is_trial") is True, body(r)[:200])
r = c.post("/api/pro/manual", json={"method": "Easypaisa", "txn_id": "12345678901",
                                    "plan": "six_month"}, headers=H)
d = r.get_json() or {}
check("pro manual request pending", r.status_code == 200 and d.get("status") == "pending", body(r)[:200])
r = c.get("/api/pro/status"); d = r.get_json() or {}
check("pro status pending + amount 60000",
      (d.get("latest_request") or {}).get("status") == "pending"
      and (d.get("latest_request") or {}).get("amount") == 60000, body(r)[:220])
check("pro/request page 200", c.get("/pro/request").status_code == 200)
r = c.post("/api/pro/manual", json={"method": "Easypaisa", "txn_id": "abc", "plan": "monthly"}, headers=H)
check("ghalat txn ID reject", bool((r.get_json() or {}).get("error")))

# ---- admin approve -> Active ----
admin = A.app.test_client()
from werkzeug.security import generate_password_hash
conn = A.get_db()
conn.execute("INSERT OR REPLACE INTO users (email,name,password,ip_address,created_at,verified,session_version) "
             "VALUES (?,?,?,?,?,1,1)", ("admin@test.local", "Admin", generate_password_hash("AdminPass1"),
                                        "127.0.0.1", "2026-12-28 00:00:00"))
conn.commit(); conn.close()
admin.get("/login")
r = admin.post("/login", data={"email": "admin@test.local", "password": "AdminPass1",
                               "csrf_token": csrf(admin)})
check("admin login", r.status_code in (301, 302))
check("admin page 200", admin.get("/admin").status_code == 200)
check("admin analytics 200", admin.get("/admin/analytics").status_code == 200)
conn = A.get_db()
req = conn.execute("SELECT id FROM pro_requests WHERE email='user@test.local'").fetchone()
conn.close()
r = admin.post("/admin/approve", data={"request_id": str(req["id"]), "csrf_token": csrf(admin)})
check("admin approve", r.status_code in (301, 302, 200), str(r.status_code))
r = c.get("/api/pro/status"); d = r.get_json() or {}
check("pro status ACTIVE after approve",
      d.get("is_pro") is True and d.get("is_trial") is False, body(r)[:220])
# reject/revoke/broadcast routes maujood + guard
r = admin.post("/admin/broadcast", data={"subject": "Test", "message": "Salam", "audience": "all",
                                         "csrf_token": csrf(admin)})
check("admin broadcast route", r.status_code in (301, 302, 200), str(r.status_code))
r = admin.post("/admin/revoke", data={"email": "nobody@test.local", "csrf_token": csrf(admin)})
check("admin revoke route (unknown user safe)", r.status_code in (301, 302, 200), str(r.status_code))
r = admin.post("/admin/reject", data={"request_id": "99999", "csrf_token": csrf(admin)})
check("admin reject route (unknown safe)", r.status_code in (301, 302, 200), str(r.status_code))

# ---- first-50 offer khatam hone par regular price ----
conn = A.get_db()
for i in range(50):
    conn.execute("INSERT INTO pro_requests (email,method,txn_id,status,plan,amount,reference,created_at) "
                 "VALUES (?,?,?,?,?,?,?,?)",
                 (f"paid{i}@test.local", "Easypaisa", f"9{i:010d}", "approved", "monthly",
                  10000, f"AJ-TEST{i:04d}", "2026-12-28 00:00:00"))
conn.commit(); conn.close()
state = A._pricing_state()
check("50 approved ke baad offer band", state["offer_active"] is False)
check("offer ke baad regular PKR", state["plans"]["monthly"]["payable_pkr"] == 16667
      and state["plans"]["yearly"]["payable_usd"] == 723)
check("pricing page regular dikhata", "offer khatam" in body(c.get("/pricing")))

# ---- account: export, change password, forgot/reset, logout-all, delete ----
r = c.get("/api/account/export")
check("account export", r.status_code == 200, str(r.status_code))
r = c.post("/api/account/change-password",
           json={"current": "TestPass1", "new": "NewPass123"}, headers=H)
check("change password", r.status_code == 200 and not (r.get_json() or {}).get("error"), body(r)[:200])
c.get("/forgot")
r = c.post("/forgot", data={"email": "user@test.local", "csrf_token": csrf(c)})
check("forgot OTP step", r.status_code in (200, 301, 302))
check("reset page 200", c.get("/reset-password").status_code == 200)
r = c.post("/api/account/logout-all", json={}, headers=H)
check("logout-all", r.status_code == 200, body(r)[:160])
# dobara login (naya password) phir delete
c.get("/login")
r = c.post("/login", data={"email": "user@test.local", "password": "NewPass123", "csrf_token": csrf(c)})
check("re-login naya password", r.status_code in (301, 302))
H = {"X-CSRF-Token": csrf(c)}
r = c.post("/api/account/delete", json={"confirm": "DELETE"}, headers=H)
check("account delete", r.status_code == 200 and not (r.get_json() or {}).get("error"), body(r)[:200])
c.get("/login")
r = c.post("/logout", data={"csrf_token": csrf(c)})
check("logout route", r.status_code in (301, 302, 200))

# ---- resend OTP route maujood (guard) ----
r = c.post("/resend-otp", data={"csrf_token": csrf(c)})
check("resend-otp route", r.status_code in (200, 301, 302, 400, 403, 429), str(r.status_code))

# ---- emoji / purana rang scan (templates) ----
tpl_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
emoji_re = re.compile(r'[\U0001F000-\U0001FAFF☀-➿⬀-⯿⌚-⏺]')
bad = []
for fn in sorted(os.listdir(tpl_dir)):
    txt = open(os.path.join(tpl_dir, fn), encoding="utf-8").read()
    if emoji_re.search(txt): bad.append(fn + ":emoji")
    if re.search(r'#7c3aed|#ec4899|#e50914', txt, re.I): bad.append(fn + ":purple")
    if "/static/theme.css" not in txt: bad.append(fn + ":no-theme")
check("har template: emoji nahi, purple nahi, theme hai", not bad, ",".join(bad))

# ---- routes gin-ti (koi function miss nahi) ----
routes = sorted({str(r) for r in A.app.url_map.iter_rules()})
print(f"\nTotal routes: {len(routes)}")
for rt in routes: print("  " + rt)

passed = sum(1 for _, ok, _ in RESULTS if ok)
print(f"\n=== {passed}/{len(RESULTS)} PASS ===")
sys.exit(0 if passed == len(RESULTS) else 1)
