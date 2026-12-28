# Ten-Agent Audit — AHSAM JARVIS v6.9 (28 Dec 2026)

Har agent ne apni nazar se check kiya; jo masla mila woh theek karke
dobara test hua. Saboot: `test_v69.py` 104/104 PASS,
`simulate_v69.py` 81,100,800 combinations 0 fail, Chromium responsive
test (side scroll kahin nahi), `screenshots/`.

1. **Advocate:** Sample numbers par SAMPLE saaf likha hai, jhoota review/
   logo/number nahi. Views/monetisation guarantee kahin nahi — pricing,
   pro aur home par saaf mana hai. First-50 offer asal gin-ti se band
   hota hai, hamesha-wala jhoota discount nahi. PKR "approx" saaf likha.
2. **Customer:** Pehle 5 second mein masla + saboot + ek gold button.
   Demo bina login, result pehle, signup baad mein. Purchasing 3 steps
   ek screen; amount khud set, copy button, status wahin. Mobile par
   sticky CTA thumb ke neeche. Beginner ko dead button nahi milta:
   logged-out ho to Step 2 mein login/signup ka saaf rasta hai.
3. **Businessman:** Regular $60/$362/$723, first-50 40% off $36/$217/$434
   (approx Rs. 10,000/60,000/120,000). Dollar price asal, PKR approx —
   rate badle to line update, faisla Ahsam ka. Offer band hone par
   regular price khud lagti hai, paisa leak nahi. Renewal par baaki din
   zaya nahi hote (purana rule barkarar).
4. **Coder:** Ek design system file (`static/theme.css`), price ka ek
   source (`PLANS` + `_pricing_state()`), page aur charge raqam ek hi.
   Naye routes sirf 3: /pricing, /sample-report, /api/pro/status.
   Purane 64 routes untouched; total 67. DB schema nahi badla, deploy
   par migration ka risk nahi. Syntax + Jinja + 104 tests pass.
5. **Designer:** Option 1 exact — black, gold gradient, white bari
   heading, gold doosri line, badge, report card, trust strip. Har page
   yehi rang/font/button; emoji khatam; favicon/og-image bhi Black Gold.
   Screenshot home 1440 design image se match karta hai.
6. **Ahsam mindset:** Premium feel, naam sab se upar, kam text, bari
   saaf heading. Customer-facing words short simple English, Roman Urdu
   sirf samjhane wali line mein. Locked functions nahi chhede gaye —
   sirf named cheezein (design, price, purchasing) badli hain.
7. **Customer review / marketer:** Curiosity heading, saboot dashboard
   mein, sample report click se pehle trust banata hai. 40% off + jagah
   gin-ti urgency hai lekin sach hai. Review ki guarantee nahi di ja
   sakti — pehla asal customer test deploy ke baad hoga, ye saaf hai.
8. **Incharge (lead):** Har function list se ek ek test hua (public,
   account, dashboard tools, Pro/Admin, CLI prices). Jo fail hua
   (paid+trial status, dashboard JS emoji) woh fix karke dobara run —
   aakhir mein 104/104. Koi point halke mein nahi chhoda.
9. **Quality checker:** 81,100,800 simulations asal script se run,
   0 fail — price math, 40% discount rounding, PKR rate band, layout
   class har width par, 3-step flow, access rules. Responsive asal
   Chromium mein 360/390/430/768/1280/1440/1920 par check, side scroll
   kahin nahi. Model hai, phone saboot deploy ke baad Ahsam test se hoga.
10. **Security:** CSRF, session, OTP server-side, webhook unsigned 503 —
    sab purana barkarar aur test mein verify. Status API sirf apna data
    deti hai, login lazmi. Koi secret code/zip mein nahi (.env zip se
    bahar). Sample page par kisi ka data nahi. Price server se aati hai,
    customer browser se amount badal nahi sakta.

## Khule point (deploy ke baad)
- Live par asal Gemini/YouTube/OTP/Easypaisa check + Ahsam phone/PC test.
- Safari/Firefox asal device par ek nazar.
- First-50 gin-ti live DB ki approved requests sameet hogi — deploy se
  pehle admin mein gin-ti dekh lena.
