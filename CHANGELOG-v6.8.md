# AHSAM JARVIS PRO v6.8 — Changelog (24 Dec 2026)

Structure plan: `~/workspace/JARVIS-STRUCTURE-PLAN-24DEC.md`
Base: v6.7 ki copy. **Deploy NAHI hua** — sirf code tayyar hai.

## Kya badla
1. **Company pehchan har footer mein (19/19 templates):**
   `© 2026 Ahsam 2D Animation Company · Owner: Muhammad Ahsam Khan · Lahore, Pakistan`
   Landing, Pro, Pro Request, teeno free tools, Login, Signup, Forgot, Reset,
   Verify OTP, Pro Success, Dashboard, About, Privacy, Terms, Refund, Admin,
   Admin Analytics — sab mein. Jahan footer pehle nahi tha (About, Dashboard,
   auth pages) wahan chhoti footer line jodi gayi, layout nahi toda.
2. **About page:** "Owner & CEO — Ahsam 2D Animation Company" title line,
   bio mein company paragraph, Ventures mein company card, footer links
   (Privacy/Terms/Refund) + company line. Purani baatein (Businessman,
   Amazon Seller, founder, channels) sab barkarar.
3. **Privacy / Terms / Refund:** shuru mein company naam wali line
   (Ahsam 2D Animation Company, Owner Muhammad Ahsam Khan, Lahore) +
   footer company line. Baaki policy text untouched.
4. **Pro page (templates/pro.html):**
   - Naya section "Pro kyun lein? Doosre tools se alag kya hai?" —
     Roman Urdu/Asia creator, kam-bheed niche topics, ideas+script+
     thumbnail+SEO ek jagah, unlimited use, Easypaisa (card nahi),
     7-day free trial pehle check.
   - **Koi jhooti guarantee nahi:** saaf likha hai ke views/subscribers/
     monetisation ki guarantee nahi di jati — ye content, mehnat aur
     consistency par hai.
   - **Activation ke 5 steps numbered:** plan chunein → Easypaisa payment →
     WhatsApp screenshot (+ account email) → Transaction ID submit →
     payment check ke baad usually chand ghanton mein activation,
     status My Pro Request par; 24 ghante mein na ho to WhatsApp.
   - Pricing wahi: Monthly Rs. 10,000 / 6-month Rs. 57,000 / 1-year Rs. 111,600.
5. **Version v6.8:** app.py title + changelog, `/api/health` → `"v6.8"`,
   dashboard brand-sub, User-Agent, approve_pro.py / backup_db.py,
   README + DEPLOY-CHECKLIST title/health/zip naam. Purani version
   history (v6.7, v6.6...) comments mein barkarar hai.

## Kya NAHI chheda
Tools, login/signup/OTP, admin, APIs, routes, pricing (PLANS), Easypaisa
number, DB schema, security logic — sab v6.7 jaisa hi hai. Sirf template
text/footer, Pro copy, aur version strings badli hain.

## Test saboot
- Python syntax: `py_compile` app.py, approve_pro.py, backup_db.py — pass.
- Saare 19 templates Jinja parse — pass.
- Flask test client smoke (local, temp DB): `/api/health` v6.8, `/`,
  `/about`, `/pro`, `/privacy`, `/terms`, `/refund`, `/login`, `/signup`,
  free tools pages — 200 + company footer maujood.
- Pricing check: pro.html + app.py PLANS mein 10,000 / 57,000 / 111,600 barkarar.
- Guarantee scan: pro.html mein guarantee sirf "guarantee NAHI dete" wale
  jumle mein hai.
