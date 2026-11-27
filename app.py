
import os
from dotenv import load_dotenv
load_dotenv()
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import hashlib
import random
import re
import io
import time
import json
from gtts import gTTS
from googleapiclient.discovery import build
from google import genai
from pytrends.request import TrendReq

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "fallback_secret")

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=GEMINI_API_KEY)

def init_db():
    conn = sqlite3.connect('jarvis.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users 
                 (email TEXT PRIMARY KEY, name TEXT, password TEXT, ip_address TEXT)''')
    conn.commit()
    conn.close()
init_db()

def hash_pwd(pwd):
    return hashlib.sha256(pwd.encode()).hexdigest()

@app.route('/')
def home():
    if 'user' in session: return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user' not in session: return redirect(url_for('login'))
    return render_template('dashboard.html', username=session['user'])

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip()
        pwd = request.form['password']
        conn = sqlite3.connect('jarvis.db')
        c = conn.cursor()
        c.execute("SELECT name, password FROM users WHERE email=?", (email,))
        user = c.fetchone()
        conn.close()
        
        if user and user[1] == hash_pwd(pwd):
            session['user'] = user[0]
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid email or password", "error")
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form['name'].strip()
        email = request.form['email'].strip()
        pwd = request.form['password']
        captcha = request.form['captcha']
        correct_captcha = request.form['correct_captcha']
        user_ip = request.remote_addr
        
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            flash("Invalid email format", "error")
        elif len(pwd) < 8 or not re.search(r"[A-Z]", pwd) or not re.search(r"[0-9]", pwd):
            flash("Password must be 8+ chars, include 1 uppercase & 1 number.", "error")
        elif captcha != correct_captcha:
            flash("Wrong CAPTCHA answer.", "error")
        else:
            conn = sqlite3.connect('jarvis.db')
            c = conn.cursor()
            
            # IP Check (Bypass local for testing)
            if user_ip != '127.0.0.1':
                c.execute("SELECT email FROM users WHERE ip_address=?", (user_ip,))
                if c.fetchone():
                    conn.close()
                    flash("Security Block: Only one account allowed per device.", "error")
                    n1, n2 = random.randint(1, 9), random.randint(1, 9)
                    return render_template('signup.html', n1=n1, n2=n2, ans=n1+n2)
            
            c.execute("SELECT email FROM users WHERE email=?", (email,))
            if c.fetchone():
                conn.close()
                flash("Email already registered.", "error")
            else:
                conn.close()
                # Generate OTP
                otp = str(random.randint(100000, 999999))
                session['temp_user'] = {'name': name, 'email': email, 'pwd': pwd, 'ip': user_ip}
                session['otp'] = otp
                # Simulated Email Flash
                flash(f"SIMULATED EMAIL: Aapka OTP hai {otp}", "success")
                return redirect(url_for('verify_otp'))
                
    n1, n2 = random.randint(1, 9), random.randint(1, 9)
    return render_template('signup.html', n1=n1, n2=n2, ans=n1+n2)

@app.route('/verify_otp', methods=['GET', 'POST'])
def verify_otp():
    if 'temp_user' not in session: return redirect(url_for('signup'))
    
    if request.method == 'POST':
        entered_otp = request.form['otp']
        if entered_otp == session.get('otp'):
            u = session['temp_user']
            conn = sqlite3.connect('jarvis.db')
            c = conn.cursor()
            c.execute("INSERT INTO users VALUES (?, ?, ?, ?)", (u['email'], u['name'], hash_pwd(u['pwd']), u['ip']))
            conn.commit()
            conn.close()
            
            session.pop('temp_user', None)
            session.pop('otp', None)
            flash("Account verified successfully! Please login.", "success")
            return redirect(url_for('login'))
        else:
            flash("Incorrect OTP. Please try again.", "error")
            
    return render_template('verify_otp.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

# --- API ENDPOINTS ---
@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    data = request.json
    channel_name = data.get('channel')
    if not channel_name: return jsonify({"error": "Channel name required"})
    try:
        yt = build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
        q = channel_name.strip()
        if q.startswith("@"):
            r = yt.channels().list(part="id", forHandle=q[1:]).execute()
            cid = r["items"][0]["id"] if r.get("items") else None
        else:
            r = yt.search().list(part="snippet", q=q, type="channel", maxResults=1).execute()
            cid = r["items"][0]["snippet"]["channelId"] if r.get("items") else None
            
        if not cid: return jsonify({"error": "Channel not found."})
        
        r = yt.channels().list(part="snippet,statistics", id=cid).execute()
        c = r["items"][0]; s = c["statistics"]; n = c["snippet"]
        st = {"name": n["title"], "subs": int(s.get("subscriberCount",0)), "views": int(s.get("viewCount",0))}
        
        prompt = f"YouTube strategist ho. Roman Urdu mein short analysis do. Channel: {st['name']}, Subs: {st['subs']}, Views: {st['views']}. Format: 1. Overview 2. Growth Strategy 3. Next Video Idea"
        for i in range(3):
            try:
                ai_res = client.models.generate_content(model="gemini-3.6-flash", contents=prompt).text
                break
            except:
                time.sleep(2); ai_res = "AI analysis failed."
        return jsonify({"result": ai_res})
    except Exception as e: return jsonify({"error": str(e)})

@app.route('/api/trends', methods=['POST'])
def api_trends():
    data = request.json
    kw = data.get('keyword')
    if not kw: return jsonify({"error": "Keyword required"})
    try:
        pytrends = TrendReq(hl='en-US', tz=360)
        pytrends.build_payload([kw], timeframe='today 1-m')
        df = pytrends.interest_over_time()
        if df.empty: return jsonify({"error": "No data found"})
        
        # Prepare chart data
        dates = df.index.strftime('%Y-%m-%d').tolist()
        values = df[kw].tolist()
        return jsonify({"dates": dates, "values": values, "keyword": kw})
    except Exception as e: return jsonify({"error": str(e)})

@app.route('/api/voiceover', methods=['POST'])
def api_voiceover():
    data = request.json
    text = data.get('text')
    lang = data.get('lang', 'ur')
    if not text: return jsonify({"error": "Text required"})
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        filename = f"voice_{int(time.time())}.mp3"
        tts.save(os.path.join("static", filename))
        return jsonify({"audio_url": f"/static/{filename}"})
    except Exception as e: return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
