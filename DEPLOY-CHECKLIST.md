# AHSAM JARVIS PRO v6.3 - Deploy Checklist (Roman Urdu)

**Live site:** https://Ahsamkhan.pythonanywhere.com (PythonAnywhere FREE, SQLite)

## v6.3 mein kya naya hai? (v6.2 se farq) — PROFESSIONAL AUDIT FIXES
1. **Security Critical:** Stripe webhook secret ke baghair 503; signup password/OTP server-side DB mein (session mein sirf email); SECRET_KEY missing/default ho to app start nahi hoti.
2. **Security High:** Reset OTP expiry; har AI tool par free limit; trending cache + rate limit; voiceover random naam + purani files delete; CSRF har form/API par; Secure cookie + security headers; XSS fix; OTP `secrets` se; SQLite WAL.
3. **Medium/Low:** 7-day session; resend OTP; /forgot rate limit; asli terms.html; privacy/refund sahi (sirf Easypaisa, WhatsApp); free limits har jagah ek jaise (public 3/day, logged-in 10/day); approve_pro.py sirf paid requests approve karta hai; requirements pinned.
4. **v6.2 ka sab kuch barkarar** — landing, free tools, SEO, My Library, Easypaisa Pro flow, GSC verified.

## Deploy steps (PythonAnywhere) — USER KHUD KAREGA, sirf ye 4 steps
1. **Zip download karein** (PC par) → PythonAnywhere **Files** tab par upload karein.
2. **Bash console** kholo aur ye likhein:
   ```
   cd ~ && unzip -o jarvis-pro-v6.3-clean.zip -d ahsam-jarvis
   ```
3. **Web** tab kholo → app ke neeche **Disable** dabao, phir **Enable** dabao. (Sirf Reload dabane se purana worker nahi badalta — Disable+Enable lazmi hai.)
4. **Check karein:** browser mein `https://Ahsamkhan.pythonanywhere.com/api/health` kholo — `{"ok": true, "version": "v6.3"}` aana chahiye. Phir `/pro` kholo (Easypaisa number dikhna chahiye) aur signup test karein.

## Har mahine (lazmi — free account)
- Web tab par **"Run until 1 month from today"** dabana hai, warna site band ho jayegi. Pehli deadline: **27 Dec 2026**. Reminder har mahine 26 tareekh ko aata hai.

## Pro activate karna (admin — Ahsam)
User Rs. 499 Easypaisa par bhejta hai → WhatsApp par screenshot → site par transaction ID submit karta hai. Phir PythonAnywhere **Bash console** mein:
```
cd ~/ahsam-jarvis
python3 approve_pro.py --list        # pending (paid) requests dekho
python3 approve_pro.py --approve <user-email>   # Pro activate karo
```
`--approve` sirf usi email par kaam karta hai jiski paid request (`pending`) mojood ho — bina payment ke approve nahi hota.

## .env — kahan hai, kya hai
- `.env` file `/home/Ahsamkhan/` mein hai (project folder `ahsam-jarvis/` mein NAHI). App wahan se keys load karta hai.
- Keys: `SECRET_KEY`, `YOUTUBE_API_KEY`, `GEMINI_API_KEY`, `SMTP_HOST/PORT/USER/PASS` (Gmail App Password). Ye sab pehle se set hain — deploy ke baad dobara set karne ki zaroorat nahi.
- **SECRET_KEY kabhi default nahi:** v6.3 mein agar SECRET_KEY missing ya default ho to app start nahi hogi. `.env` delete na karein.

## Google Search Console (pehle se done — dobara karne ki zaroorat nahi)
- Property https://Ahsamkhan.pythonanywhere.com verified hai (HTML meta tag, landing.html mein).
- Sitemap submitted: `https://Ahsamkhan.pythonanywhere.com/sitemap.xml`.
- Google indexing mein 2-3 din lagte hain — "Pages" mein check karte raho.

## Local test (PC par)
```
cd Jarvis_Pro_Web
pip install -r requirements.txt
# .env pehle se hai to wahi chalega; nahi hai to .env.example ko .env bana kar keys bharein
python app.py
# http://127.0.0.1:5000
```
Test karein: `/` kholo (landing, login redirect NAHI) → `/tools/analyzer`, `/tools/thumbnail`, `/tools/titles` (har ek 3 dafa — 4th dafa free-limit message) → `/sitemap.xml`, `/robots.txt` → `/pro` (Rs. 499 + Easypaisa number) → `/refund`, `/privacy`, `/terms` → Signup → OTP → Login → Dashboard (saare tools) → My Library (save, dobara kholo, delete) → `/api/health` → `{"ok": true, "version": "v6.3"}`.

## GitHub update
- Repo `khanahsam818-pixel/ahsam-jarvis` kholo, nayi `app.py` aur `templates/` folder upload karke purani replace karein, Commit dabao.
- `.env` aur `jarvis.db` kabhi upload NA karein.
- Commit message: "JARVIS PRO v6.3 - security audit fixes (webhook, server-side OTP, CSRF, limits, Easypaisa only)"

## IMPORTANT - Keys
- Purani YouTube / Gemini keys 27 Nov 2026 ko rotate ho chuki hain (nayin keys live hain). Nayi keys kabhi chat/file mein share na karein.
- Stripe abhi use nahi hota — card payment band hai, sirf Easypaisa manual flow live hai.
