# AHSAM JARVIS PRO v6.9 - Deploy Checklist (Roman Urdu)

**Live site:** https://Ahsamkhan.pythonanywhere.com (PythonAnywhere FREE, SQLite)

## v6.9 mein kya naya hai? (v6.8 se farq) — BLACK GOLD + PRICING + 3-STEP PURCHASING
- Har page Black Gold, emoji khatam, responsive (360/390/430/768/1280/1440/1920 Chromium test, side scroll nahi).
- Naye pages /pricing + /sample-report. Price regular $60/$362/$723, first 50 ko 40% off $36/$217/$434 (approx Rs. 10,000/60,000/120,000).
- Purchasing 3 steps ek screen, status wahin. Tests 104/104 PASS, simulations 81,100,800 / 0 fail.
- **Deploy sirf Ahsam ke hukm par.** Deploy se pehle: DB backup, admin mein approved gin-ti check (first-50), zip `jarvis-pro-v6.9-clean.zip`.
- Deploy ke baad check: /api/health v6.9, home/pricing/sample/pro mobile par, asal OTP, ek tool asal AI jawab, test Pro request status.

## v6.8 mein kya naya hai? (v6.7 se farq) — COMPANY IDENTITY + PRO PAGE
- Har template (19/19) footer mein: © 2026 Ahsam 2D Animation Company · Owner: Muhammad Ahsam Khan · Lahore, Pakistan.
- About page par Owner & CEO — Ahsam 2D Animation Company line + company card; Privacy/Terms/Refund mein company naam.
- Pro page: professional "kyun lein / doosre tools se alag kya hai" copy (Roman Urdu/Asia creator, kam-bheed niche, ideas+script+thumbnail+SEO ek jagah, 7-day trial) — views/monetisation ki KOI guarantee nahi, sachi baat saaf likhi hai. Activation ke 5 steps numbered (plan → Easypaisa → WhatsApp screenshot → Transaction ID → usually chand ghanton mein activation).
- Version v6.8 (health, dashboard, User-Agent). Pricing wahi: Monthly Rs. 10,000 / 6-month Rs. 57,000 / 1-year Rs. 111,600.
- Tools, login, admin, APIs, routes — kuch nahi chheda.

## v6.7 mein kya naya hai? (v6.6 se farq) — EDITOR / QA PASS
1. **CRITICAL fix — /api/trending rate limit ulta tha:** dashboard trending kabhi load nahi hota tha (pehli 30 requests hamesha 429). Ab theek hai.
2. **Free usage sirf kamyab AI call par count** — fail/down call use nahi khati; key check limit se pehle; user errors mein .env/key detail nahi.
3. **Renewal:** Pro renew karne par baaki din zaya nahi hote (purani expiry se extend — app.py + approve_pro.py CLI).
4. **/pro/request logged-out user ko /login par bhejta hai** (JSON 401 nahi). Status Roman Urdu + PKT dates.
5. **Analytics PKT par** (aaj/7d/30d) + free budget PKT midnight par reset; admin visits + bots analytics mein nahi ginte.
6. **Rate limits DB-backed** (2 workers shared); **data retention** 90 din (visits/geo/usage) + audit 180 din; **owner alert sab admins ko**; **broadcast background + audience** (sab/Pro/Free).
7. **Verify-OTP resume** (browser band ho to email se session wapas); **account delete par visits email anonymize**; **txn ID pending request par update**; **admin search + sahi COUNT total + PKT dates + confirm dialogs**.
8. **UX polish:** auth pages Roman Urdu; login/signup values preserve; password meter fix; logout POST-only; usage meter refresh; niche click par research tab; best upload day Roman Urdu; copy fallback; Chart.js fail message; textareas maxlength; landing table saaf; SITE_NOTICE banner; robots.txt mein auth/admin disallow.
9. **Backup API:** `backup_db.py` ab SQLite backup API use karta hai (WAL-safe).
10. **v6.6 ka sab kuch barkarar** — Pro expiry, 3-plan pricing, trial, admin + analytics, payments, security fixes.

## v6.6 mein kya naya hai? (v6.5 se farq) — REVENUE LEAK FIX + ADMIN + TRIAL
1. **Pro expiry:** Pro ab plan ke mutabiq 30 / 180 / 365 din — expiry ke baad auto Free. Purane lifetime Pro users ko ek dafa 30 din ki grace (migration).
2. **3-plan pricing:** Monthly Rs. 10,000 / 6-month Rs. 57,000 (5% off) / 1-year Rs. 111,600 (7% off). Rs. 499 har jagah se khatam.
3. **7-day free Pro trial:** sirf naye signups — dashboard mein countdown.
4. **Server-side usage:** free = roz 10 TOTAL AI uses (logout/login se reset nahi). Pro-only: Voiceover Studio, Editor Plan download, AI Chat coach.
5. **Admin dashboard `/admin`:** ADMIN_EMAILS wale emails hi admin. Request queue, approve/reject/revoke, revenue, broadcast. CLI fallback bhi hai. **Visitor analytics `/admin/analytics`:** views, unique visitors, top pages, device/browser/OS, country splits (neeche Analytics section dekho).
6. **Payments:** Stripe dead button hataya. txn ID numeric 9–12 digits + unique. "My Pro request" status page + reference number. awaiting_payment 48h mein auto-expire.
7. **Security:** forgot-password OTP server-side, session_version, resend-OTP send-then-update, audit_log, escAttr().
8. **Account tab:** plan/expiry, change password, logout-all, data export, delete account. **Backup script:** `backup_db.py` (neeche dekho).
9. **v6.5 ka sab kuch barkarar** — chat privacy, voiceover 429 + Browser se Suno, mobile drawer, /about page, saare security fixes.

## v6.5 mein kya naya hai? (v6.4 se farq) — CHAT PRIVACY + VOICEOVER + MOBILE
1. **Chat privacy:** Login par purane account ka chat history clear — ek browser mein account badlo to purana chat nahi dikhta. (v6.6 note: free-usage counters ab login par clear NAHI hote.)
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
   cd ~ && unzip -o jarvis-pro-v6.9-clean.zip -d ahsam-jarvis
   ```
   (v6.8 ka zip flat hai — files seedha `ahsam-jarvis/` mein jati hain, koi move step nahi chahiye.)
3. **Web** tab kholo → app ke neeche **Disable** dabao, phir **Enable** dabao. (Sirf Reload dabane se purana worker nahi badalta — Disable+Enable lazmi hai.)
4. **Check karein:** browser mein `https://Ahsamkhan.pythonanywhere.com/api/health` kholo — `{"ok": true, "version": "v6.8"}` aana chahiye. Phir `/pro` kholo (3 plans + Easypaisa number dikhna chahiye) aur signup test karein.

## ADMIN_EMAILS set karna (lazmi — warna /admin nahi khulega)
- **Owner apna JARVIS login email** `.env` mein daalein (jo email se aap JARVIS mein login karte hain):
  ```
  ADMIN_EMAILS=apna-email@example.com
  ```
  (`.env` file `/home/Ahsamkhan/` mein hai — project folder mein NAHI.)
- Ek se zyada admin hon to comma se likhein: `ADMIN_EMAILS=email1@example.com,email2@example.com`
- `.env` badalne ke baad **Web tab par Disable + Enable** dobara karein (warna naya env var load nahi hoga).
- ⚠️ **`.env` mein line add karne se pehle check karein ke file ke aakhir mein newline hai** — warna nayi line pichli line se chipak jayegi (jaise `SMTP_PASS=...ADMIN_EMAILS=...`) aur dono kharab ho jayenge. Bash console mein pehle ye likhein: `tail -c1 ~/.env | od -c` — agar aakhir mein `\n` nahi dikhe to pehle `echo "" >> ~/.env` likhein, phir apni line add karein. Add karne ke baad `grep ADMIN_EMAILS ~/.env` se verify karein ke wo apni line par hai.

## Visitor Analytics (`/admin/analytics`)
- **Kya dikhta hai:** total users + naye signups (aaj/7 din/30 din), total page views + unique visitors (IP se, aaj/7 din/30 din/sab), top 10 pages, device / browser / OS splits (count + %), country split top 10 (top city ke saath), recent 50 visits (PKT time, page, location, device, browser, user email ya 'guest').
- **Kaise kaam karta hai:** har GET page load ki ek row `visits` table mein save hoti hai (page, IP, country/city, device, browser, OS, email agar login ho). `/api/*`, `/static/*`, `/admin*`, favicon/robots/sitemap aur bots/crawlers log nahi hote. Tracking kabhi request ko slow ya fail nahi karta — geo lookup background thread mein hota hai. Purana data automatic delete hota hai: visits 90 din, audit log 180 din.
- **Location kaise milti hai:** (1) app folder mein `GeoLite2-Country.mmdb` file ho aur `geoip2` library install ho to location local milti hai (koi network call nahi — sab se behtar); (2) warna free `ip-api.com` se milti hai (background thread, 2 sec timeout, 30 din ka cache `geo_cache` table mein); (3) kuch bhi fail ho ya IP private/localhost ho to country = 'Unknown'. **Note:** free hosting (PythonAnywhere) par ip-api.com ki lookup aksar block ya rate-limit hoti hai — is liye live par bohat si rows 'Unknown' ho sakti hain; analytics page par iski warning khud dikhti hai.
- **GeoLite2 file lagana (optional, behtar location ke liye):** MaxMind ki site se free `GeoLite2-Country.mmdb` download karein → PythonAnywhere Files mein `ahsam-jarvis/` folder mein upload karein → Bash console mein `pip install geoip2 --user` → Web tab Disable + Enable. (File MaxMind account mangta hai — free hai.)
- **Privacy:** Privacy Policy §1 mein visit logging likhi hai — page, IP, device, country sirf analytics ke liye, kabhi becha nahi jata, kisi ki pehchan ke liye use nahi hota.
- ADMIN_EMAILS unset ho to **koi admin nahi hota** — `/admin` sab ko dashboard par wapas bhej dega (safe default).
- Verify karein: admin email se login karke `https://Ahsamkhan.pythonanywhere.com/admin` kholo — dashboard dikhna chahiye. Doosre account se kholo to wapas dashboard par jana chahiye.

## Har mahine (lazmi — free account)
- Web tab par **"Run until 1 month from today"** dabana hai, warna site band ho jayegi. Pehli deadline: **27 Dec 2026**. Reminder har mahine 26 tareekh ko aata hai.

## Pro activate karna (admin — Ahsam)
User apne plan ki raqam (Monthly Rs. 10,000 / 6-month Rs. 57,000 / 1-year Rs. 111,600) Easypaisa par bhejta hai → WhatsApp par screenshot → site par transaction ID submit karta hai. Phir 2 tareeqe hain:
- **Asaan tareeqa — /admin page:** admin email se login karke `https://Ahsamkhan.pythonanywhere.com/admin` kholo → request queue mein **Approve** dabao. (Reject aur Revoke bhi wahin hain.)
- **CLI fallback — Bash console:**
```
cd ~/ahsam-jarvis
python3 approve_pro.py --list        # pending (paid) requests dekho
python3 approve_pro.py --list-pro    # active Pro users + expiry dekho
python3 approve_pro.py --approve <user-email> --plan monthly   # Pro activate karo (plan: monthly / six_month / yearly)
python3 approve_pro.py --revoke <user-email>   # Pro khatam karo
```
`--approve` sirf usi email par kaam karta hai jiski paid request (`pending`) mojood ho — bina payment ke approve nahi hota. Renewal ho to baaki din zaya nahi hote (purani expiry se extend hota hai). Owner ko har nayi request par email bhi aata hai (sab admins ko).

## Backup (roz — lazmi)
- **Roz backup lo:** Bash console mein `cd ~/ahsam-jarvis && python3 backup_db.py` — `backups/jarvis-YYYYMMDD-HHMMSS.db` ban jayega (timestamped copy).
- **Backup ko PC par download kar lo** (Files tab se) — sirf server par backup rakhna kaafi nahi.
- **Restore test (mahine mein ek dafa):** backup file ko test naam se copy karke app chalao aur check karo ke users/requests dikhte hain:
  ```
  cp backups/jarvis-YYYYMMDD-HHMMSS.db /tmp/test-restore.db
  DB_PATH=/tmp/test-restore.db python3 app.py   # phir http://127.0.0.1:5000/api/health check karo
  ```
  Backup bina test ke backup nahi hota — corrupt backup se restore nahi hota.
- **Restore live (sirf zaroorat par):** pehle maujooda `jarvis.db` ki copy banao, phir backup ko `jarvis.db` bana kar Web tab Disable+Enable karo.

## .env — kahan hai, kya hai
- `.env` file `/home/Ahsamkhan/` mein hai (project folder `ahsam-jarvis/` mein NAHI). App wahan se keys load karta hai.
- Keys: `SECRET_KEY`, `YOUTUBE_API_KEY`, `GEMINI_API_KEY`, `SMTP_HOST/PORT/USER/PASS` (Gmail App Password), **`ADMIN_EMAILS` (naya — upar dekho)**. Ye sab pehle se set hain (ADMIN_EMAILS ke ilawa) — deploy ke baad dobara set karne ki zaroorat nahi.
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
Test karein: `/` kholo (landing, login redirect NAHI) → `/tools/analyzer`, `/tools/thumbnail`, `/tools/titles` (har ek 3 dafa — 4th dafa free-limit message) → `/sitemap.xml`, `/robots.txt` → `/pro` (3 plans + Easypaisa number) → `/refund`, `/privacy`, `/terms` → Signup → OTP → Login (7-day trial countdown dikhna chahiye) → Dashboard (FREE badge + "Aaj 0/10 use" meter, trending niches load honi chahiye — pehle 429 nahi aana chahiye) → koi AI tool 11 dafa chalao (11th dafa limit message + /pro link) → Voiceover/Chat/Editor tab kholo (🔒 locked + Pro link) → `/pro/request` (koi request nahi) → My Library (save, dobara kholo, delete) → `/api/health` → `{"ok": true, "version": "v6.8"}`. Admin test: admin email se login → `/admin` khulta hai (search box + PKT dates + approve/reject confirm); doosre account se `/admin` dashboard par wapas bhejta hai. Mobile par check karein: ☰ button se sidebar khulta hai, ⭐ Pro link dikhta hai, Voiceover mein Browser se Suno kaam karta hai (Pro account se).

## GitHub update
- Repo `khanahsam818-pixel/ahsam-jarvis` kholo, nayi `app.py` aur `templates/` folder upload karke purani replace karein, Commit dabao.
- `.env` aur `jarvis.db` kabhi upload NA karein.
- Commit message: "JARVIS PRO v6.8 - Company identity + Pro page (v6.7 Editor/QA pass included): trending rate-limit fix, usage-on-success, renewal extension, PKT analytics, DB rate limits, OTP resume, admin search, Roman Urdu auth, logout CSRF fix"

## IMPORTANT - Keys
- Purani YouTube / Gemini keys 27 Nov 2026 ko rotate ho chuki hain (nayin keys live hain). Nayi keys kabhi chat/file mein share na karein.
- Stripe abhi use nahi hota — card payment band hai, sirf Easypaisa manual flow live hai.
