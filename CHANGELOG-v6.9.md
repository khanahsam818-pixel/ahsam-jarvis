# AHSAM JARVIS PRO v6.9 — Changelog (28 Dec 2026)

Base: v6.8 ki copy (`jarvis-pro-v6.8-backup-28dec.zip` backup rakha hai).
**Deploy NAHI hua** — sirf build + test + clean zip tayyar hai.
Design: Option 1 Black Gold Premium (plan: PLAN-OPTION1-BLACK-GOLD-28DEC.md).

## Kya badla
1. **Black Gold design system har page par** (`static/theme.css`):
   black background, gold gradient button/logo, white heading, gold doosri
   line. Landing, Pricing, Sample Report, Pro, Login/Signup/OTP/Forgot/Reset,
   Dashboard, teeno free tools, About, Privacy, Terms, Refund, Admin,
   Admin Analytics, Pro Request, Pro Success — ek bhi page purana purple nahi.
   **Emoji khatam** (templates + app strings scan se verify).
2. **Home Option 1 exact:** upar AJ logo + AHSAM JARVIS, Product, Sample
   Report, Pricing, Login, Start Free gold button. Left gold badge
   "AI-POWERED YOUTUBE INTELLIGENCE", heading "Know why your videos
   don't grow.", Try Free Demo gold button, See sample report link,
   "No card required · Takes ~2 minutes · 7-day free Pro trial".
   Right asal dashboard jaisa report card. Neeche trust strip.
   Free demo form, tools, 3 steps, Free vs Pro, FAQ — sab barkarar.
3. **Sample Report saaf:** home card + naya `/sample-report` page, dono par
   "SAMPLE REPORT" chip aur saaf note ke numbers example hain, kisi asal
   channel/customer ke nahi. **Koi jhoota review, logo ya number nahi**
   (design image wala "Tech Explained 482K" nahi liya gaya).
4. **Price dollars mein:** Regular **$60 / $362 / $723**.
   **First 50 customers 40% off: $36 / $217 / $434**,
   approx **Rs. 10,000 / 60,000 / 120,000** Easypaisa.
   50 approved paid customers poore hote hi offer khud band ho jata hai
   aur regular PKR approx Rs. 16,667 / 100,000 / 200,000 lagta hai
   (`_pricing_state()` — page par dikhne wali aur charge hone wali raqam
   hamesha ek hi). Baaki jagah (landing, terms, privacy, dashboard,
   schema) bhi nayi qeemat.
5. **`/pricing` page naya** (404 fix): 3 plan cards, regular kata hua,
   sale price, PKR approx, first-50 jagah gin-ti, 3-step purchasing
   samjhaya gaya, Free/trial card, guarantee-nahi wali saaf baat.
6. **Purchasing 5 steps se 3, ek hi screen (`/pro`):**
   Step 1 plan choose (amount khud set), Step 2 Easypaisa number + amount
   copy button ke saath, pay karke Transaction ID wahin, Step 3 status
   wahin (Pending / Active, naye `/api/pro/status` se).
   WhatsApp screenshot sirf masla ho to. `/pro?plan=six_month` se plan
   pehle se selected aata hai. Purana `/pro/request` status page barkarar.
7. **Responsive:** mobile 360/390/430, tablet 768, MacBook 1280/1440,
   desktop 1920 — Chromium (Chrome engine) mein asal test, **kisi page
   par side scroll nahi** (9 public pages x 7 widths + dashboard x 5 widths).
   Mobile par sticky gold CTA thumb ke neeche, nav do line mein saaf.
8. **Version v6.9:** `/api/health`, dashboard brand-sub, User-Agent,
   approve_pro.py / backup_db.py. Favicon gold AJ, og-image Black Gold.
   Sitemap mein /pricing + /sample-report.

## Kya NAHI chheda
Saare maujooda functions barkarar: public demo/analyzer/thumbnail/titles/
trending, signup/OTP/resend/login/forgot/reset/logout, dashboard ke saare
tools (Analyze, Compare, Trending, Ideas, Script, SEO, Check, Planner,
Chat+history, Subtitles, Trends, Voiceover, Library, Thumbnail, Hooks,
Titles, Editor, Retention, Publish, Viral Score), usage 10 free/day,
7-day trial, Pro request/manual payment, checkout/webhook (dormant),
success page, Admin approve/reject/revoke/broadcast/analytics,
approve_pro CLI, DB schema, security logic. Sirf design, qeemat,
/pricing, /sample-report aur /api/pro/status joda gaya.
Ek chhota fix: paid Pro + trial dono hon to status "Active" dikhta hai
(pehle trial bhi saath dikhta tha).

## Test saboot
- `test_v69.py`: **104/104 PASS** — saare pages, public APIs, signup→OTP→
  login, har dashboard tool asal run, library, purchasing pending→admin
  approve→Active, first-50 band hone par regular price, account
  export/change-password/forgot/logout-all/delete, admin pages/broadcast/
  reject/revoke, emoji/purple/theme scan. AI/YouTube/email test doubles
  se chale (live keys wala asal jawab deploy ke baad check hoga).
- `simulate_v69.py`: **81,100,800 combinations, 0 fail** (customer x width
  x browser x net x maksad x plan/offer/login/channel/niche/waqt).
  Model hai, sale ki guarantee nahi.
- Responsive Chromium test: side scroll kahin nahi; screenshots
  `screenshots/` folder mein (home 1440/390/360, pricing/pro/dashboard 390).
- Ten-agent audit: `TEN-AGENT-AUDIT-v6.9.md`.

## Rukawat / sach
- Live deploy nahi hua (hukm yahi tha). Deploy ke baad live par: asal
  Gemini/YouTube jawab, OTP email, Easypaisa asal payment, Ahsam ke
  phone/PC par final check — ye sab live check baaki hai.
- First-50 gin-ti approved paid customers se hoti hai; live DB mein pehle
  se approved requests hon to woh gin-ti mein shamil hongi.
- Safari/Firefox asal device test nahi hua (Chromium/Chrome engine hua hai);
  CSS standard hai, phir bhi Ahsam phone test final saboot hoga.
