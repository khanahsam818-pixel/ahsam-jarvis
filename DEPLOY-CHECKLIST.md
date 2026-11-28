# AHSAM JARVIS PRO v6.5 - Deploy Checklist (Roman Urdu)

**Live site:** https://Ahsamkhan.pythonanywhere.com (PythonAnywhere FREE, SQLite)

## v6.5 mein kya naya hai? (v6.4 se farq) — CHAT PRIVACY + VOICEOVER + MOBILE
1. **Chat privacy:** Login par purane account ka chat history + free-usage clear — ek browser mein account badlo to purana chat nahi dikhta.
2. **Voiceover 429 fix:** Google rate limit (429) par TLD fallback + saaf message; **Browser se Suno** button — server fail ho to browser khud suna de.
3. **Mobile fix:** Sidebar drawer ban gaya (☰ button), content pehle dikhta hai; sidebar + topbar mein **⭐ Pro — Upgrade Karein** link — pehle dashboard se /pro ka rasta hi nahi tha.
4. **v6.4 ka sab kuch barkarar** — /about page, photo, Person schema, ZIP flat layout, saare security fixes.

## v6.4 mein kya naya hai? (v6.3 se farq) — PROFESSIONAL ABOUT PAGE
1. **Naya /about page:** Muhammad Ahsam — Businessman | Amazon Seller, Lahore, Pakistan. Photo `static/ahsam.jpg` se (na ho to "MA" monogram fallback), Person JSON-LD schema (koi social links nahi), WhatsApp contact button.
2. **SEO:** /about sitemap mein shamil, landing footer mein About link.
3. **ZIP flat layout:** is baar zip mein files top level par hain — unzip ke baad koi move step nahi chahiye.
4. **v6.3 ka sab kuch barkarar** — saare security fixes, landing, free tools, SEO, My Library, Easypaisa Pro flow, GSC verified.

## Deploy steps (PythonAnywhere) — USER KHUD KAREGA, sirf ye 4 steps
1. **Zip download karein** (PC par) → PythonAnywhere **Files** tab par upload karein.
2. **Bash console** kholo aur ye likhein:
   ```
   cd ~ && unzip -o jarvis-pro-v6.5-clean.zip -d ahsam-jarvis
   ```
   (v6.5 ka zip flat hai — files seedha `ahsam-jarvis/` mein jati hain, koi move step nahi chahiye.)
3. **Web** tab kholo → app ke neeche **Disable** dabao, phir **Enable** dabao. (Sirf Reload dabane se purana worker nahi badalta — Disable+Enable lazmi hai.)
4. **Check karein:** browser mein `https://Ahsamkhan.pythonanywhere.com/api/health` kholo — `{"ok": true, "version": "v6.5"}` aana chahiye. Phir `/pro` kholo (Easypaisa number dikhna chahiye) aur signup test karein.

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
- **SECRET_KEY kabhi default nahi:** v6.5 mein agar SECRET_KEY missing ya default ho to app start nahi hogi. `.env` delete na karein.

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
Test karein: `/` kholo (landing, login redirect NAHI) → `/tools/analyzer`, `/tools/thumbnail`, `/tools/titles` (har ek 3 dafa — 4th dafa free-limit message) → `/sitemap.xml`, `/robots.txt` → `/pro` (Rs. 499 + Easypaisa number) → `/refund`, `/privacy`, `/terms` → Signup → OTP → Login → Dashboard (saare tools) → My Library (save, dobara kholo, delete) → `/api/health` → `{"ok": true, "version": "v6.5"}`. Mobile par check karein: ☰ button se sidebar khulta hai, ⭐ Pro link dikhta hai, Voiceover mein Browser se Suno kaam karta hai.

## GitHub update
- Repo `khanahsam818-pixel/ahsam-jarvis` kholo, nayi `app.py` aur `templates/` folder upload karke purani replace karein, Commit dabao.
- `.env` aur `jarvis.db` kabhi upload NA karein.
- Commit message: "JARVIS PRO v6.5 - chat privacy, voiceover 429 fix, mobile drawer + Pro link"

## IMPORTANT - Keys
- Purani YouTube / Gemini keys 27 Nov 2026 ko rotate ho chuki hain (nayin keys live hain). Nayi keys kabhi chat/file mein share na karein.
- Stripe abhi use nahi hota — card payment band hai, sirf Easypaisa manual flow live hai.
