# AHSAM JARVIS PRO v6.9 — Black Gold Premium (build tayyar, deploy baaki Ahsam ke hukm par)

**Live site:** https://Ahsamkhan.pythonanywhere.com
**GitHub:** khanahsam818-pixel/ahsam-jarvis

## v6.9 mein kya naya hai? (v6.8 se farq) — OPTION 1 BLACK GOLD + PRICING
- Har page ek hi Black Gold style (`static/theme.css`), emoji khatam, mobile 360/390/430, tablet, MacBook, desktop — side scroll nahi (Chromium test).
- Home Option 1 exact + Sample Report card (numbers saaf SAMPLE, jhoota review nahi). Naye pages: `/pricing`, `/sample-report`.
- Price: regular $60/$362/$723; first 50 customers 40% off $36/$217/$434 (approx Rs. 10,000/60,000/120,000). 50 approved ke baad offer khud band.
- Purchasing 3 steps ek screen (`/pro`): plan, Easypaisa copy + Transaction ID, status wahin (Pending/Active).
- Tests: `test_v69.py` 104/104 PASS, `simulate_v69.py` 81,100,800 combinations 0 fail. Detail: CHANGELOG-v6.9.md, TEN-AGENT-AUDIT-v6.9.md.
- Saare purane functions barkarar. **Deploy nahi hua** — v6.8 abhi live hai.

## v6.8 mein kya naya hai? (v6.7 se farq) — COMPANY IDENTITY + PRO PAGE
- Har template (19/19) footer mein: © 2026 Ahsam 2D Animation Company · Owner: Muhammad Ahsam Khan · Lahore, Pakistan.
- About page par Owner & CEO — Ahsam 2D Animation Company line + company card; Privacy/Terms/Refund mein company naam.
- Pro page: professional "kyun lein / doosre tools se alag kya hai" copy (Roman Urdu/Asia creator, kam-bheed niche, ideas+script+thumbnail+SEO ek jagah, 7-day trial) — views/monetisation ki KOI guarantee nahi, sachi baat saaf likhi hai. Activation ke 5 steps numbered (plan → Easypaisa → WhatsApp screenshot → Transaction ID → usually chand ghanton mein activation).
- Version v6.8 (health, dashboard, User-Agent). Pricing wahi: Monthly Rs. 10,000 / 6-month Rs. 57,000 / 1-year Rs. 111,600.
- Tools, login, admin, APIs, routes — kuch nahi chheda.

## v6.7 mein kya naya hai? (v6.6 se farq) — EDITOR / QA PASS
- **CRITICAL fix — /api/trending rate limit ulta tha:** pehli 30 requests hamesha 429 deti thin, dashboard trending kabhi load nahi hota tha. Ab theek hai — dashboard khulte hi niches + Pakistan trending videos dikhte hain.
- **Free usage sirf kamyab call par count:** pehle fail hone wali AI call (key missing, Gemini down) bhi 10 mein se ek use kha jati thi. Ab key check limit se pehle hota hai aur use sirf kamyabi par count hota hai. User-facing errors mein .env/key detail nahi — "AI abhi available nahi hai".
- **Renewal:** Pro renew karne par baaki din zaya nahi hote — nayi validity purani expiry se extend hoti hai (app.py + approve_pro.py CLI dono mein).
- **/pro/request logged-out user ko /login par bhejta hai** (pehle raw JSON 401 deta tha). Status Roman Urdu mein + PKT dates.
- **Analytics PKT par:** "aaj/7 din/30 din" ab PKT day hain (pehle UTC — 01:00 PKT ki visit "kal" gini jati thi); free budget bhi PKT midnight par reset. Admin visits + bots/crawlers analytics mein count nahi hote.
- **Rate limits DB-backed:** 2 gunicorn workers mein shared, restart par reset nahi. **Data retention:** visits/geo/usage 90 din, audit log 180 din (Privacy §1 mein likha hai). **Owner alert sab admins ko** (pehle sirf pehle admin ko). **Broadcast background thread + audience** (sab / Pro / Free).
- **Verify-OTP resume:** browser band ho gaya ho to email dobara likh kar pending signup resume hoti hai. **Account delete par visits email bhi anonymize.** **Txn ID pending request par update** ho sakta hai (typo theek karein). **Admin search + sahi total COUNT** (pehle LIMIT 200 ki wajah se total ghalat tha), PKT dates, approve/reject confirm dialogs.
- **UX polish:** auth pages Roman Urdu mein; login/signup mein values preserve; password meter sirf asal requirements par score karta hai; logout POST-only (GET logout CSRF band); usage meter har tool call ke baad refresh; niche card click par research tab khulta hai; best upload day Roman Urdu mein; copy fallback (non-HTTPS par bhi); Chart.js fail ho to dostana message; textareas par maxlength; landing Free vs Pro table saaf (trial row hataya, note neeche); "ElevenLabs jaisi voice" → "AI voice"; SITE_NOTICE banner (terms §8 — env var se landing + dashboard par notice); robots.txt mein auth/admin pages disallow.
- **Backup:** `backup_db.py` ab SQLite backup API use karta hai (WAL mode mein direct copy inconsistent ho sakti thi).
- **Performance:** plan status ek request mein ek hi dafa DB se (per-request cache); static files par session DB check nahi; Gemini fail path tez (3 models, 0.5s sleep); pytrends timezone PKT (300).
- **v6.6 ka sab kuch barkarar** — Pro expiry, 3-plan pricing, 7-day trial, server-side usage, admin + analytics, payments trust, security fixes.

## v6.6 mein kya naya hai? (v6.5 se farq) — REVENUE LEAK FIX + ADMIN + TRIAL
- **Pro expiry:** Pro ab hamesha ke liye nahi — plan ke mutabiq 30 / 180 / 365 din (pro_until). Purane lifetime Pro users ko ek dafa 30 din ki grace mili hai (migration, init_db mein).
- **3-plan pricing:** Monthly Rs. 10,000 / 6-month Rs. 57,000 (5% off) / 1-year Rs. 111,600 (7% off). Har jagah Rs. 499 khatam (landing, /pro, privacy, terms, README, checklist).
- **7-day free Pro trial:** sirf naye signups ko — dashboard mein countdown, khatam hote hi auto Free.
- **Server-side usage:** free users ko roz 10 TOTAL AI uses (sab tools mila kar, user_usage table). Logout/login se limit reset NAHI hoti (v6.5 mein session counter clear hota tha — ab band). Chat history ab bhi login par clear hoti hai (v6.5 privacy fix barkarar).
- **Pro-only features:** Voiceover Studio, Editor Plan download, AI Chat coach — free users ko locked state + upgrade link dikhta hai.
- **Admin dashboard `/admin`:** ADMIN_EMAILS env var wale emails hi admin hain (unset ho to koi admin nahi). User list, Pro list with expiry, request queue (email + age), approve/reject/revoke, revenue, analytics, broadcast email. CLI fallback: `approve_pro.py --list / --list-pro / --approve email --plan monthly / --revoke email`.
- **Visitor analytics `/admin/analytics`:** har page view log hota hai (visits table) — total views + unique visitors (aaj/7 din/30 din/sab), top pages, device / browser / OS splits, country split (top 10, top city ke saath), recent visits (PKT time). Location: GeoLite2 file ho to local lookup, warna ip-api.com (background thread, 30-day cache); fail ho to 'Unknown'. Privacy Policy §1 mein visit logging likhi hai.
- **Payments:** Stripe dead button hataya (webhook code dormant hai). txn ID numeric 9–12 digits + unique. "My Pro request" status page (`/pro/request`) + reference number (AJ-XXXXXXXX). awaiting_payment 48h mein auto-expire. Owner ko har nayi request par email.
- **Security:** forgot-password OTP server-side (pending_resets), session_version (password reset par purani sessions khatam), resend-OTP send-then-update, audit_log table, href contexts mein escAttr().
- **Account tab:** email, plan, expiry, renew, change password, logout-all (doosre devices), data export (JSON), delete account.
- **SEO/polish:** sitemap mein real lastmod, favicon + og:image, /pro par meta/OG + JSON-LD offers.
- **Backup:** `backup_db.py` (timestamped copy) + DEPLOY-CHECKLIST mein daily backup + restore test instructions.

## v6.5 mein kya naya hai? (v6.4 se farq)
- **Chat privacy fix:** Login par pichle account ka chat history clear hoti hai — ek browser mein account badalne par purana chat kabhi nahi dikhta. (v6.6 note: free-usage counters ab login par clear NAHI hote — usage server-side hai.)
- **Voiceover 429 fix:** gTTS 429 (Google rate limit) par TLD fallback (com → co.uk), `lang_check` band (ek request kam), aur saaf 429 message. Server fail ho to **Browser se Suno** button — browser khud voice suna deta hai.
- **Mobile fix:** Sidebar ab drawer hai — mobile par ☰ button se khulta hai, content pehle dikhta hai. Sidebar aur topbar mein **⭐ Pro — Upgrade Karein** link (`/pro`) — pehle dashboard se payment ka rasta hi nahi tha.
- **v6.4 ka sab kuch barkarar:** /about page (Muhammad Ahsam, photo, Person schema), ZIP flat layout, saare security fixes.

## v6.4 mein kya naya hai? (v6.3 se farq)
- **Naya /about page:** Muhammad Ahsam — Businessman | Amazon Seller, Lahore, Pakistan. Photo `static/ahsam.jpg` se (na ho to "MA" monogram fallback), Person JSON-LD schema (koi social links nahi), WhatsApp contact button. Landing footer mein About link, /about sitemap mein.
- **ZIP flat layout:** zip mein files top level par hain — unzip ke baad koi move step nahi chahiye.
- **v6.3 ke security fixes barkarar:** Stripe webhook 503 baghair secret; signup password/OTP server-side DB table (`pending_signups`) mein; `SECRET_KEY` missing/default ho to app start nahi hoti; CSRF; Secure cookie + security headers; free limit har AI tool par; SQLite WAL.

## Features
- **Payment (Easypaisa manual, 3 plans):** `/pro` page — regular $60/$362/$723, first 50 ko 40% off $36/$217/$434 (approx Rs. 10,000/60,000/120,000). User plan choose karta hai, Easypaisa number+amount copy karke pay karta hai, Transaction ID usi screen par submit karta hai, status wahin dekhta hai (screenshot sirf masla ho to) (numeric 9–12 digits, unique). Admin usually chand ghanton mein Pro activate karta hai — `/admin` se ya CLI: `python3 approve_pro.py --list` phir `python3 approve_pro.py --approve <email> --plan monthly`.
- **Visitor analytics (`/admin/analytics`):** har page view log hota hai — total views + unique visitors (aaj/7 din/30 din/sab), top pages, device / browser / OS splits, country split (top 10, top city ke saath), recent 50 visits (PKT time). Location: GeoLite2 file ho to local, warna ip-api.com (background thread, 30-day cache); fail ho to 'Unknown'. Privacy Policy §1 mein visit logging likhi hai.
- **Database — SQLite:** `jarvis.db` file. `init_db` tables auto-banata hai (users, saved_items, pro_requests, pending_signups, pending_resets, user_usage, audit_log, visits, geo_cache, rate_limits).
- **Email OTP:** Signup → Gmail OTP → verify → login. SMTP (Gmail App Password) set nahi to signup nahi hoga — dostana error, kabhi crash nahi.
- **Public landing page (`/`):** Hero, asal free demo (channel analyze, bina login roz 3), 9 tools, 3 steps, Free vs Pro table, FAQ, footer. Logged-in user ko "Open Dashboard" button.
- **Public free tools (bina login, roz 3 per tool):** `/tools/analyzer`, `/tools/thumbnail`, `/tools/titles`.
- **Freemium (logged-in):** Free users — roz 10 TOTAL AI uses (sab tools mila kar, server-side). Naye signups ko 7 din ka free Pro trial. Pro unlimited + Voiceover Studio, Editor Plan download, AI Chat coach (sirf Pro).
- **My Library:** Apna kaam save karein (analyzer, ideas, script, thumbnail, SEO, hooks, titles, editor, planner, chat) — max 100 items, sirf apni items dikhti hain.
- **SEO:** title/description/keywords, Open Graph, JSON-LD, `/sitemap.xml`, `/robots.txt`. Google Search Console verified (HTML meta tag landing.html mein hai — kabhi mat hatao).
- **Dashboard:** Pakistan trending videos + trending niches auto-load. 15+ tools: Analyzer, Compare, Ideas, Script, SEO, Subtitles, Checker, Planner, Trends, Voiceover, AI Chat, Thumbnail Studio, Hook & Title Lab, Editor Plan, Retention, Publish Checklist, Viral Score.

## Run locally
```
pip install -r requirements.txt
cp .env.example .env
# fill .env with real keys
python app.py
# open http://127.0.0.1:5000
```

## Deploy on PythonAnywhere (free)
1. Is zip ko PC par download karein → PythonAnywhere **Files** tab par upload karein.
2. **Bash console** mein: `cd ~ && unzip -o jarvis-pro-v6.8-clean.zip -d ahsam-jarvis`
3. **Web** tab → app kholo → **Disable** phir **Enable** dabao (Reload se purana worker nahi badalta).
4. Check karein: `/api/health` → `{"ok": true, "version": "v6.8"}`. Phir `/pro` aur signup test karein.
5. **Har mahine:** Web tab par "Run until 1 month from today" dabana hai (free account band ho jata hai warna).
6. `.env` file `/home/Ahsamkhan/` mein hoti hai (project folder mein NAHI) — keys wahan se load hoti hain.

## Environment variables (.env)
- `SECRET_KEY` (lamba random — missing/default ho to app start nahi hogi)
- `YOUTUBE_API_KEY`, `GEMINI_API_KEY`
- `ADMIN_EMAILS` (comma-separated — **owner apna JARVIS login email yahan daalein**, warna `/admin` kisi ko nahi khulega; unset = koi admin nahi)
- Email OTP ke liye: `SMTP_HOST=smtp.gmail.com`, `SMTP_PORT=587`, `SMTP_USER`, `SMTP_PASS` (Gmail App Password, 16 chars)
- Stripe optional (abhi use nahi hota): `STRIPE_SECRET_KEY`, `STRIPE_PUBLISHABLE_KEY`, `STRIPE_PRICE_ID`, `STRIPE_WEBHOOK_SECRET`

## Security notes
- Never commit `.env` or `jarvis.db`. No API key, secret ya payment credential hardcoded anywhere.
- Gemini model kabhi hardcode nahi — app khud available flash models dhoondta hai (gemini-3.5-flash-lite / gemini-3-flash pehle).
- `/api/health` sirf `{"ok": true, "version": "v6.8"}` deta hai — koi config flag nahi.
- **Backup:** roz `python3 backup_db.py` chalao (timestamped copy `backups/` mein). Restore test: copy ko `jarvis.db` bana kar app chalao — backup bina test ke backup nahi hota.
