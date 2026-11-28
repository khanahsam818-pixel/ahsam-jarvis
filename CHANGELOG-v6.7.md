# AHSAM JARVIS PRO v6.7 — CHANGELOG (Editor / QA Pass)

**Base:** v6.6 (live) → v6.7. **Deploy:** v6.6 jaisa hi — zip unzip, Disable+Enable, `.env` untouched.
**Pricing unchanged:** Pro Rs. 10,000/month; 6-month Rs. 57,000; 1-year Rs. 111,600. Easypaisa manual only. No Stripe, no JazzCash.

Har issue ka fix neeche hai. Severity: **Critical** (product toota hua tha) / **Important** (galat data, security, UX toot) / **Polish** (chhoti kharabiyan).

---

## Critical

### C1 — `/api/trending` rate limit ulta tha (dashboard trending kabhi load nahi hota tha)
- **Issue:** `api_trending` mein `if not rate_limited(...)` tha — pehli 30 requests/hour hamesha 429 deti thin. Dashboard har load par `/api/trending` mangta hai, is liye user ko login ke baad pehli cheez "Error: Bohat zyada requests" dikhti thi aur trending niches + Pakistan trending videos kabhi load nahi hote the.
- **Fix:** `app.py` `api_trending` — `if rate_limited(...)` (bina `not`). Ab pehli call 200 deti hai, 31st call 429.

### C2 — Free usage fail/down call par bhi khatam ho jata tha
- **Issue:** `free_limit_ok` counter ko call se PEHLE increment karta tha, aur limit check key-availability check se pehle chalta tha. Gemini/YouTube key missing ho ya call fail ho jaye to bhi user ka 1 use zaya ho jata tha (roz sirf 10 hain).
- **Fix:** `free_limit_ok` ab sirf CHECK karta hai (count nahi). Naya helper `_record_usage(email)` sirf kamyab return se pehle call hota hai (analyze, compare, ideas, script, seo, check, planner, trends, thumbnail, hooks, titles, retention — 12 tools). Har tool mein key-availability check limit check se pehle aata hai. Pro-only tools (chat, voiceover, editor) se dead `free_limit_ok` calls hataye (wo `_require_pro()` ke baad kabhi relevant nahi the). Deterministic tools (subtitles, publish, viral-score) pehle ki tarah bina limit ke hain. Public tools (`public_limit_ok`) unchanged.

### C3 — Renewal par baaki Pro din zaya ho jate the
- **Issue:** `_activate_pro` hamesha `pro_until = ab + plan din` set karta tha. Pro user 10 din pehle renew kare to 10 din khatam. Wahi bug `approve_pro.py` CLI `approve()` mein bhi tha.
- **Fix:** dono jagah nayi validity `max(ab, purani pro_until)` se shuru hoti hai (agar purani expiry abhi valid hai to).

### C4 — `/pro/request` logged-out user ko raw JSON 401 deta tha
- **Issue:** page route hone ke bawajood `require_login()` (JSON 401) use karta tha — user ko blank JSON dikhta tha.
- **Fix:** logged-out user `/login` par redirect hota hai.

---

## Important

### I1 — Analytics "aaj/7d/30d" UTC the, display PKT tha
- **Issue:** `admin_analytics` mein day boundaries UTC midnight se bante the — 01:00 PKT ki visit "kal" gini jati thi. `_today_str()` bhi UTC tha, is liye 10-use budget PKT midnight par nahi, subah 05:00 PKT par reset hota tha.
- **Fix:** PKT-based boundaries — `admin_analytics` mein PKT midnight ko UTC mein convert karke `ts` se compare; `_today_str()` ab `(datetime.now() + PKT_OFFSET)` se banta hai. Naya constant `PKT_OFFSET = timedelta(hours=5)`.

### I2 — Admin visits + bots analytics inflate karte the
- **Issue:** `_track_visit` admin ke apne page views aur Googlebot jaisi crawlers ko bhi count karta tha.
- **Fix:** `/admin*` paths skip; common bot user-agents skip (bot, crawler, spider, slurp, duckduckbot, baiduspider, yandexbot, facebookexternalhit, twitterbot, linkedinbot, WhatsApp, telegram, applebot, petalbot, ahrefsbot, semrushbot).

### I3 — Koi data retention nahi tha
- **Issue:** visits, geo_cache, user_usage, audit_log, pending_signups/resets hamesha barhte the; Privacy Policy mein koi retention period nahi likha tha.
- **Fix:** `_cleanup_old_rows()` — visits/geo_cache/user_usage 90 din, audit_log 180 din, pending OTP rows 1 din, rate-limit rows 1 ghanta. `admin_dashboard` + `admin_analytics` load par chalta hai. Privacy Policy §1 mein retention line add ki.

### I4 — Error messages mein ops detail leak hoti thi
- **Issue:** `ai_key_error()` aur key-missing messages mein ".env", "GEMINI_API_KEY", "YOUTUBE_API_KEY", "gTTS install nahi hai", "pytrends install nahi hai" likha tha — user ko internal detail dikhti thi.
- **Fix:** sab user-facing messages dostana hain, e.g. "AI abhi available nahi hai — thodi der mein dobara try karein." / "Analyzer abhi available nahi hai — thodi der mein dobara try karein."

### I5 — Rate limits in-memory the (2 workers = 2 buckets, restart par reset)
- **Issue:** `_rate_attempts` dict per-process tha — gunicorn ke 2 workers mein alag buckets, restart par sab reset.
- **Fix:** DB-backed `rate_limits` table (ip, key, ts + index). Sab workers share karte hain. DB down ho to fail-open (login kabhi is wajah se nahi toot-ta).

### I6 — Admin user total 200 par cap tha
- **Issue:** `signup_total = len(users)` tha jahan users `LIMIT 200` se aate the — 200 se zyada users par total ghalat dikhta tha.
- **Fix:** `COUNT(*)` query se total. Admin mein user search bhi hai (email/name LIKE).

### I7 — Owner alert sirf pehle admin ko jata tha
- **Issue:** `_notify_owner_new_request` `sorted(admins)[0]` ko email karta tha.
- **Fix:** sab admins ko email jata hai.

### I8 — Broadcast request mein synchronously bhejta tha, sirf "all users"
- **Issue:** 100 users par request timeout ho sakta tha; audience choice nahi thi.
- **Fix:** background daemon thread (`_broadcast_worker`) + audience select (sab / Pro / Free). Flash "Broadcast shuru ho gaya", result audit log mein aata hai.

### I9 — Verify-OTP mein browser band ho to koi recovery nahi thi
- **Issue:** `pending_email` session khatam ho to seedha /signup par bhej diya jata tha, halanke server-side pending row valid hoti thi.
- **Fix:** verify page par resume form — email dobara likhne par valid pending row milne par session restore ho jata hai.

### I10 — Account delete ke baad user ka email visits rows mein reh jata tha
- **Issue:** Privacy §7 full removal ka wada karta hai, lekin `visits.email` delete nahi hota tha.
- **Fix:** `api_account_delete` mein `UPDATE visits SET email=NULL WHERE email=?`.

### I11 — Pending request ki txn ID mein typo theek nahi ho sakta tha
- **Issue:** mistyped txn ID wali pending request ko update karne ka rasta nahi tha (sirf awaiting_payment → pending upgrade tha).
- **Fix:** pending request par txn ID/plan/amount update ho sakta hai; duplicate check apni khud ki row ko exclude karta hai (aur owner ko dobara notify karta hai).

### I12 — `_plan_status` har API call mein 2–3 dafa DB query karta tha
- **Issue:** `is_pro_user()` → `_plan_status()` → DB; `free_limit_ok()` → `is_pro_user()`; `_require_pro()` → `is_pro_user()`.
- **Fix:** Flask `g` par per-request cache (shallow copy return hoti hai; koi caller dict mutate nahi karta — verify kiya).

### I13 — Session-version check har request par DB query karta tha (static files par bhi)
- **Issue:** `_make_session_permanent` har request par chalta tha, CSS/JS/image par bhi.
- **Fix:** `/static/` paths par early return.

### I14 — Dashboard niche cards kuch nahi karte the
- **Issue:** `useNiche()` research tab ka input bhar deta tha lekin tab switch nahi karta tha — user dashboard par rehta aur kuch nazar nahi aata tha. `loadNiches()` `/api/trending` dobara fetch karta tha.
- **Fix:** `useNiche()` pehle `showTabById('research')` karta hai, phir input + `getIdeas()`. `loadTrending()` data `window._trendingData` mein save karta hai; `loadNiches()` wahi reuse karta hai (dobara fetch nahi).

### I15 — Usage meter tool call ke baad refresh nahi hota tha
- **Issue:** meter server-rendered tha; `/api/usage` mojood tha lekin koi call nahi karta tha.
- **Fix:** `refreshUsage()` — `post()` ke har response ke baad `/api/usage` fetch karke `#usageMeter` update karta hai.

### I16 — `/pro` par "Meri Pro Request Dekhein" link trial users se chhupa tha
- **Issue:** `{% if not is_trial %}` condition.
- **Fix:** link hamesha dikhta hai (Pro/trial users ke liye /pro par; free users ke liye bhi /pro par Easypaisa section ke neeche link add kiya — pehle free user ko request status check karne ka rasta /pro par nahi tha).

### I17 — WhatsApp screenshot link mein user ka email prefill nahi hota tha
- **Issue:** wa.me text "Mera email hai:" par khatam hota tha — user ko email khud likhna padta tha.
- **Fix:** `pro_page()` se `email` pass hota hai; link mein `{{ email|urlencode }}` judta hai.

### I18 — pytrends timezone ghalat tha
- **Issue:** `TrendReq(hl="en-US", tz=360, ...)` — tz=360 UTC+6 hai; PKT UTC+5 = 300 hai.
- **Fix:** tz=300.

### I19 — Login/signup error par entered values khatam ho jati thin
- **Issue:** ghalat password/email par user ko sab kuch dobara likhna padta tha.
- **Fix:** `_login_page(fails, email)` aur `_signup_page(name, email)` values preserve karte hain (templates mein `value="{{ email or '' }}"` / `value="{{ name or '' }}"`).

### I20 — Password strength meter server se alag score karta tha
- **Issue:** meter lowercase ko bhi point deta tha (5 points) — "Abcdefgh" jaisa password "Good" dikhata tha jabke server use reject karta hai (number nahi).
- **Fix:** score sirf asal requirements par: length 8+, uppercase, number, + special bonus. Labels Roman Urdu mein (Kamzor / Theek hai / Achha / Mazboot).

---

## Polish

- **P1** Trial banner "0 din baaki!" dikhata tha jab trial aaj khatam ho raha hota tha (abhi bhi active) — ab "Aaj aakhri din!" dikhta hai. (Dashboard + /pro page dono.)
- **P2** Topbar Pro badge trial users ko expiry date nahi dikhata tha — ab `trial_until` dikhta hai.
- **P3** `pro_request.html` raw status ("awaiting_payment") aur raw UTC timestamp dikhata tha — ab Roman Urdu status labels + PKT date.
- **P4** Admin approve/reject buttons par confirm nahi tha (misclick se payment approve/reject ho jata) — dono par `confirm()` dialog hai (revoke par pehle se tha).
- **P5** Admin dashboard raw UTC timestamps dikhata tha — requests, users (joined), Pro expiry aur audit log ab PKT mein dikhte hain (route se `*_pkt` fields).
- **P6** Logout GET link tha (logout CSRF — koi bhi page user ko logout karwa sakta tha) — ab sirf POST form (landing header + dashboard topbar); `/logout` GET aaye to dashboard par bhejta hai.
- **P7** Auth pages (login, signup, verify_otp, forgot, reset) English mein the — ab headings, buttons, links Roman Urdu mein hain.
- **P8** `pro_success.html` title/body mein contradiction ("Pro Activated" vs "activate ho raha hai") — title ab "Request Mil Gayi", heading "Shukriya! Request mil gayi".
- **P9** `reset.html` "Back to signup" link ghalat tha — ab "Login par wapas jayein" + "OTP nahi aaya? Dobara bhejein" link (/forgot).
- **P10** OTP inputs mein `inputmode="numeric"` aur `autocomplete="one-time-code"` nahi tha — verify_otp + reset mein add kiya.
- **P11** Landing Free vs Pro table mein "7-day free Pro trial" row confusing thi (✓ Free ke neeche, — Pro ke neeche) — row hatayi, table ke neeche note add kiya ("Naye users ko 7 din ka free Pro trial bhi milta hai — signup ke baad automatic.").
- **P12** Landing claim "ElevenLabs jaisi voice" gTTS quality ko overstate karta tha — ab "AI voice" (landing sub + dashboard CSS comment).
- **P13** Bade textareas par maxlength nahi tha — voText 2000, checkText 5000, editorScript 6000, subText 6000, thumbScript 2000.
- **P14** Chart.js CDN fail ho to trends mein "Server error" dikhta tha — `typeof Chart === 'undefined'` guard + dostana message.
- **P15** Best upload day English weekday dikhata tha ("Monday") — Roman Urdu map (Somwaar, Mangal, Budh, Jumerat, Juma, Hafta, Itwaar).
- **P16** `copyText`/`copyVal` non-HTTPS par silently fail hote the — textarea + `execCommand('copy')` fallback (`copyStr`/`copyFallback`).
- **P17** Dashboard Account tab mein /pro/request ka link nahi tha — Pro aur Free dono branches mein "📋 Meri Pro Request Dekhein" link add kiya.
- **P18** `pro.html` plan radio selected state sirf CSS `:has()` par tha (purane browsers mein nahi) — JS fallback (`picked` class) add kiya.
- **P19** `pro.html` txn submit double-submit ho sakta tha — success par button disabled rehta hai ("Bhej Di Gayi ✓") aur input clear hota hai; error par hi dobara enable hota hai.
- **P20** Txn input par maxlength nahi tha — `maxlength="12"` add kiya.
- **P21** `robots.txt` mein /admin, /pro/request, /login, /signup, /verify-otp, /forgot, /reset-password disallow nahi the — add kiye.
- **P22** Terms §8 notice mechanism ka wada karta tha jo mojood nahi tha — `SITE_NOTICE` env var (`.env.example` mein documented) landing + dashboard par banner dikhata hai.
- **P23** Policies mein business identity nahi thi — privacy/terms/refund footers mein "AHSAM JARVIS — Muhammad Ahsam, Lahore, Pakistan" line add ki.
- **P24** Terms §3 public demo wording ghalat thi ("roz 3 channel analyze") — ab "har public tool roz 3 dafa".
- **P25** Privacy §1 mein retention line nahi thi — add ki (visits/usage 90 din, audit log 180 din).
- **P26** Sitemap `lastmod` hardcoded hain (2026-11-28) — v6.7 mein as-is rakhe (sitemap dates deploy ke waqt update hoti hain; yahan koi bug nahi).
- **P27** `api_compare` crash karta tha agar `fetch_channel` None return kare — explicit None check ("Channel nahi mila: <name>").
- **P28** `pro_requests.reference` par UNIQUE constraint nahi tha (retry loop bina constraint ke kaam nahi karta) — `init_db` mein partial unique index add kiya.
- **P29** `_geo_lookup_api` User-Agent "AHSAM-JARVIS/6.6" tha — "6.7" kiya.
- **P30** `gemini_generate` 5 models × 2 calls + 1s sleep — slow fail path (gunicorn 120s timeout ke qareeb) — ab 3 models, 0.5s sleep.
- **P31** Admin "All Users" LIMIT 200 dikhata tha bina bataye — heading mein "kul N" + "Pehle 200 users" note + search (I6 ke saath).
- **P32** `backup_db.py` SQLite file ko direct copy karta tha (WAL mode mein mid-write copy inconsistent ho sakti hai) — ab `sqlite3` backup API (`conn.backup()`).
- **P33** `is_valid_email` regex mein space allow thi — whitespace reject karta hai (`[^@\s]+@[^@\s]+\.[^@\s]+`).
- **P34** Version bump har jagah: app.py (docstring + health endpoint + geo UA), dashboard brand-sub, approve_pro.py, backup_db.py, README, DEPLOY-CHECKLIST.

---

## Deliberately NOT fixed (aur kyun)

- **Trial abuse via re-signup:** har naya signup 7-day trial leta hai (naya email = naya trial; sirf 3 accounts/IP/24h limit rokta hai). IP-based trial blocking nahi lagayi — shared networks (hostel/college/shared Wi-Fi) par false positive hote, asal users block ho jate. Known limitation.
- **No CSP:** templates mein inline scripts hain; CSP lagane ke liye saara inline JS external files mein move karna padega — bada refactor, v6.7 ke scope se bahar. v6.6 ka `escAttr()` fix barkarar hai.
- **Signup batata hai ke email registered hai** ("Email already registered") — account enumeration, low severity; standard behaviour hai aur message user-friendly hai. As-is rakha.
- **Postgres `?` → `%s` naive replacement** — live site SQLite par hai, dormant code; as-is rakha.
- **Voiceover MP3 cleanup sirf naye voiceover request par chalta hai** — acceptable; as-is rakha.
- **Admin/owner account ko bhi trial milta hai** — harmless; as-is rakha.
- **Sitemap `lastmod` hardcoded** (P26) — as-is; deploy ke waqt update hoti hain.

---

## Deploy notes (v6.6 jaisa hi)
1. Zip download → PythonAnywhere Files par upload.
2. Bash console: `cd ~ && unzip -o jarvis-pro-v6.7-clean.zip -d ahsam-jarvis`
3. Web tab: Disable → Enable.
4. Check: `/api/health` → `{"ok": true, "version": "v6.7"}`.
5. `.env` untouched rehta hai (ADMIN_EMAILS pehle se set hai). **Nayi line add karni ho to pehle check karein ke file ke aakhir mein newline hai** — warna line pichli line se chipak jayegi (v6.6 deploy mein hua tha: SMTP_PASS + ADMIN_EMAILS merge ho gaye the).
