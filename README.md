# ⚡ AHSAM JARVIS PRO v6.3 — Live on PythonAnywhere (Easypaisa + Security Fixes)

**Live site:** https://Ahsamkhan.pythonanywhere.com
**GitHub:** khanahsam818-pixel/ahsam-jarvis

## v6.3 mein kya naya hai? (v6.2 ka professional audit — sab bugs fix)
- **Security (Critical):** Stripe webhook ab secret ke baghair 503 deta hai (koi free Pro nahi); signup mein password kabhi session cookie mein nahi — password hash + OTP server-side DB table (`pending_signups`) mein; `SECRET_KEY` missing ya default ho to app start hi nahi hoti.
- **Security (High):** Reset OTP expiry check; har AI tool par free limit (10/day logged-in, 3/day public demo); trending niches cache (3h) + rate limit; voiceover MP3 random naam + 1 ghante purani files auto-delete; CSRF token har form aur state-changing API par; Secure cookie + security headers (HSTS, X-Frame-Options, nosniff); public Analyzer page mein XSS fix (sab values escape); OTP ab `secrets` se banta hai; IP limits ke liye PythonAnywhere ka `X-Real-IP`; SQLite WAL + timeout; client ko kabhi raw error nahi.
- **Medium/Low:** 7-day session expiry; chat history capped; free counters validate ke BAAD badhte hain; /api/pro/manual par duplicate/already-Pro reject + rate limit; Resend OTP endpoint; /forgot rate limit; Gemini models list 1h cache; sab AI inputs capped; login CAPTCHA 3 failed attempts ke baad; asli `terms.html` page; privacy/refund pages sahi (sirf Easypaisa, WhatsApp contact); free-limit numbers har jagah ek jaise (10/10); TEST MODE OTP khatam; approve_pro.py sirf paid (`pending`) requests approve karta hai; requirements.txt pinned; Procfile gunicorn 2 workers / 4 threads / 120s timeout.
- **Deploy:** PythonAnywhere free (SQLite). `requirements-render.txt` alag hai (gunicorn + psycopg2 + stripe) — sirf doosre hosts ke liye.

## Features
- **Payment (Easypaisa manual):** `/pro` page — Rs. 499/month. User Easypaisa number par pay karta hai, WhatsApp par screenshot bhejta hai, transaction ID site par submit karta hai. Admin 5-10 minute mein Pro activate karta hai: `python3 approve_pro.py --list` phir `python3 approve_pro.py --approve <email>`.
- **Database — SQLite:** `jarvis.db` file. `init_db` tables auto-banata hai (users, saved_items, pro_requests, pending_signups).
- **Email OTP:** Signup → Gmail OTP → verify → login. SMTP (Gmail App Password) set nahi to signup nahi hoga — dostana error, kabhi crash nahi.
- **Public landing page (`/`):** Hero, asal free demo (channel analyze, bina login roz 3), 9 tools, 3 steps, Free vs Pro table, FAQ, footer. Logged-in user ko "Open Dashboard" button.
- **Public free tools (bina login, roz 3 per tool):** `/tools/analyzer`, `/tools/thumbnail`, `/tools/titles`.
- **Freemium (logged-in):** Free users — har AI tool roz 10. Pro unlimited.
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
2. **Bash console** mein: `cd ~ && unzip -o jarvis-pro-v6.3-clean.zip -d ahsam-jarvis`
3. **Web** tab → app kholo → **Disable** phir **Enable** dabao (Reload se purana worker nahi badalta).
4. Check karein: `/api/health` → `{"ok": true, "version": "v6.3"}`. Phir `/pro` aur signup test karein.
5. **Har mahine:** Web tab par "Run until 1 month from today" dabana hai (free account band ho jata hai warna).
6. `.env` file `/home/Ahsamkhan/` mein hoti hai (project folder mein NAHI) — keys wahan se load hoti hain.

## Environment variables (.env)
- `SECRET_KEY` (lamba random — missing/default ho to app start nahi hogi)
- `YOUTUBE_API_KEY`, `GEMINI_API_KEY`
- Email OTP ke liye: `SMTP_HOST=smtp.gmail.com`, `SMTP_PORT=587`, `SMTP_USER`, `SMTP_PASS` (Gmail App Password, 16 chars)
- Stripe optional (abhi use nahi hota): `STRIPE_SECRET_KEY`, `STRIPE_PUBLISHABLE_KEY`, `STRIPE_PRICE_ID`, `STRIPE_WEBHOOK_SECRET`

## Security notes
- Never commit `.env` or `jarvis.db`. No API key, secret ya payment credential hardcoded anywhere.
- Gemini model kabhi hardcode nahi — app khud available flash models dhoondta hai (gemini-3.5-flash-lite / gemini-3-flash pehle).
- `/api/health` sirf `{"ok": true, "version": "v6.3"}` deta hai — koi config flag nahi.
