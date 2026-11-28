# ⚡ AHSAM JARVIS PRO v6.5 — Live on PythonAnywhere (Easypaisa + Security Fixes)

**Live site:** https://Ahsamkhan.pythonanywhere.com
**GitHub:** khanahsam818-pixel/ahsam-jarvis

## v6.5 mein kya naya hai? (v6.4 se farq)
- **Chat privacy fix:** Login par pichle account ka chat history + free-usage counters clear hote hain — ek browser mein account badalne par purana chat kabhi nahi dikhta.
- **Voiceover 429 fix:** gTTS 429 (Google rate limit) par TLD fallback (com → co.uk), `lang_check` band (ek request kam), aur saaf 429 message. Server fail ho to **Browser se Suno** button — browser khud voice suna deta hai.
- **Mobile fix:** Sidebar ab drawer hai — mobile par ☰ button se khulta hai, content pehle dikhta hai. Sidebar aur topbar mein **⭐ Pro — Upgrade Karein** link (`/pro`) — pehle dashboard se payment ka rasta hi nahi tha.
- **v6.4 ka sab kuch barkarar:** /about page (Muhammad Ahsam, photo, Person schema), ZIP flat layout, saare security fixes.

## v6.4 mein kya naya hai? (v6.3 se farq)
- **Naya /about page:** Muhammad Ahsam — Businessman | Amazon Seller, Lahore, Pakistan. Photo `static/ahsam.jpg` se (na ho to "MA" monogram fallback), Person JSON-LD schema (koi social links nahi), WhatsApp contact button. Landing footer mein About link, /about sitemap mein.
- **ZIP flat layout:** zip mein files top level par hain — unzip ke baad koi move step nahi chahiye.
- **v6.3 ke security fixes barkarar:** Stripe webhook 503 baghair secret; signup password/OTP server-side DB table (`pending_signups`) mein; `SECRET_KEY` missing/default ho to app start nahi hoti; CSRF; Secure cookie + security headers; free limit har AI tool par; SQLite WAL.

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
2. **Bash console** mein: `cd ~ && unzip -o jarvis-pro-v6.5-clean.zip -d ahsam-jarvis`
3. **Web** tab → app kholo → **Disable** phir **Enable** dabao (Reload se purana worker nahi badalta).
4. Check karein: `/api/health` → `{"ok": true, "version": "v6.5"}`. Phir `/pro` aur signup test karein.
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
- `/api/health` sirf `{"ok": true, "version": "v6.5"}` deta hai — koi config flag nahi.
