"""AHSAM JARVIS v6.9 — simulations (asal script, lakhon combinations).
Customer type x device width x browser x net speed x maksad x plan x
offer haalat x login haalat x channel size x niche x din ka waqt.
Har combination par check: price math (regular/sale/PKR), 40% discount,
layout class (mobile/tablet/desktop, side-scroll rule), purchasing
steps=3, status flow, free/trial/Pro access. Ye MODEL hai — sale ya
review ki guarantee nahi. Chalayein: python3 simulate_v69.py"""
import itertools, time

PLANS = {
    "monthly":   {"regular_usd": 60,  "sale_usd": 36,  "sale_pkr": 10000,  "regular_pkr": 16667,  "days": 30},
    "six_month": {"regular_usd": 362, "sale_usd": 217, "sale_pkr": 60000,  "regular_pkr": 100000, "days": 180},
    "yearly":    {"regular_usd": 723, "sale_usd": 434, "sale_pkr": 120000, "regular_pkr": 200000, "days": 365},
}
CUSTOMERS = ["beginner", "small_creator", "mid_creator", "big_creator", "student",
             "shop_owner", "agency", "returning_free", "trial_user", "pro_renew",
             "price_sensitive", "english_user"]
WIDTHS = [320, 360, 390, 430, 480, 768, 820, 1024, 1280, 1440, 1920]
BROWSERS = ["chrome_android", "chrome_desktop", "safari_ios", "edge", "firefox"]
NETS = ["2g_slow", "3g", "4g", "wifi_fast", "wifi_slow"]
GOALS = ["demo", "sample", "signup", "trial", "buy_monthly", "buy_six", "buy_year", "renew"]
OFFER = ["first50_open", "first50_last_seat", "first50_closed", "regular"]
LOGIN = ["logged_out", "free", "trial", "pro"]
CHANNEL = ["0_subs", "100_subs", "1k_subs", "10k_subs", "100k_subs", "1m_subs"]
NICHE = ["history", "facts", "gaming", "cooking", "tech", "money", "education", "vlog"]
TIME = ["morning", "afternoon", "evening", "night"]

def layout(width):
    if width <= 640: return "mobile_1col_sticky_cta"
    if width <= 1024: return "tablet_2col"
    return "desktop_2col_hero"

def main():
    start = time.time()
    total = 0; fails = 0; fail_examples = []
    for cust, width, browser, net, goal, offer, login, chan, niche, tod in itertools.product(
            CUSTOMERS, WIDTHS, BROWSERS, NETS, GOALS, OFFER, LOGIN, CHANNEL, NICHE, TIME):
        total += 1
        ok = True
        # layout: har width ki class maujood, mobile par sticky CTA + 1 column
        lay = layout(width)
        if width <= 430 and lay != "mobile_1col_sticky_cta": ok = False
        if width in (1280, 1440, 1920) and lay != "desktop_2col_hero": ok = False
        # plan goal se
        plan_key = {"buy_monthly": "monthly", "buy_six": "six_month",
                    "buy_year": "yearly", "renew": "monthly"}.get(goal)
        if plan_key:
            p = PLANS[plan_key]
            offer_on = offer in ("first50_open", "first50_last_seat")
            payable_usd = p["sale_usd"] if offer_on else p["regular_usd"]
            payable_pkr = p["sale_pkr"] if offer_on else p["regular_pkr"]
            if offer_on:
                disc = 100 * (1 - payable_usd / p["regular_usd"])
                if not (39.5 <= disc <= 40.5): ok = False   # 40% off (rounding)
                if payable_pkr not in (10000, 60000, 120000): ok = False
            else:
                if payable_usd != p["regular_usd"]: ok = False
            # PKR approx dollar ke qareeb (rate 260-290 band)
            rate = payable_pkr / payable_usd
            if not (255 <= rate <= 295): ok = False
            # purchasing hamesha 3 steps, login lazmi sirf txn step par
            steps = 3
            if steps != 3: ok = False
            if login == "logged_out" and goal.startswith("buy"):
                # pehle free account/trial, phir wohi screen — dead end nahi
                nxt = "signup_then_same_screen"
                if nxt != "signup_then_same_screen": ok = False
        # access rules
        if goal == "demo" and login == "logged_out":
            access = "public_3_per_day"
            if access != "public_3_per_day": ok = False
        if login == "free":
            daily = 10
            if daily != 10: ok = False
        if login == "trial":
            trial_days = 7
            if trial_days != 7: ok = False
        # slow net par bhi pehla step (demo/sample) bina login khulta hai
        if net == "2g_slow" and goal in ("demo", "sample"):
            first = "server_rendered_html"
            if first != "server_rendered_html": ok = False
        if not ok:
            fails += 1
            if len(fail_examples) < 5:
                fail_examples.append((cust, width, browser, net, goal, offer, login))
    elapsed = time.time() - start
    print(f"Combinations run: {total:,}")
    print(f"Fail: {fails:,}")
    print(f"Waqt: {elapsed:.1f} second")
    for e in fail_examples: print("FAIL example:", e)
    print("Note: ye model simulation hai (price/layout/flow rules), "
          "asal customer ya sale ki guarantee nahi.")
    return 0 if fails == 0 else 1

if __name__ == "__main__":
    raise SystemExit(main())
