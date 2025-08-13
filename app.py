from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3, os, json, random, string, datetime, threading, webbrowser
from db import init_db, DB_PATH

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

def get_con():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def seed_flights_if_needed():
    con = get_con()
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS flights(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            flight_no TEXT,
            from_city TEXT,
            to_city TEXT,
            depart_time TEXT,
            arrive_time TEXT,
            status TEXT
        )
    """)
    cur.execute("SELECT COUNT(*) FROM flights")
    count = cur.fetchone()[0]
    if count == 0:
        flights_path = os.path.join(os.path.dirname(__file__), "data", "flights.json")
        if os.path.exists(flights_path):
            flights = json.load(open(flights_path, "r", encoding="utf-8"))
            for f in flights:
                cur.execute(
                    "INSERT INTO flights (flight_no, from_city, to_city, depart_time, arrive_time, status) VALUES (?,?,?,?,?,?)",
                    (f["flight_no"], f["from_city"], f["to_city"], f["depart_time"], f["arrive_time"], f["status"])
                )
            con.commit()
    con.close()

with app.app_context():
    init_db()
    seed_flights_if_needed()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat')
def chat_page():
    return render_template('chat.html')

@app.route('/admin')
def admin_page():
    return render_template('admin.html')

@app.route('/api/chat', methods=['POST'])
def api_chat():
    payload = request.get_json(force=True) or {}
    text = payload.get('message','')
    # very simple echo + intent hints
    text_low = (text or '').lower()
    if 'book' in text_low:
        return jsonify(reply="To book, click Book Now or fill the form below.")
    if 'status' in text_low or 'flight' in text_low:
        return jsonify(reply="To check status, enter flight number in 'Check Status' area.")
    if 'hi' in text_low or 'hello' in text_low:
        return jsonify(reply="Hi! I can help with bookings, status and bookings management.")
    return jsonify(reply="Sorry, I didn't understand. Try: 'book a flight' or 'check status AB123'")

@app.route('/api/book', methods=['POST'])
def api_book():
    data = request.get_json(force=True) or {}
    name = (data.get('name') or '').strip()
    email = (data.get('email') or '').strip()
    from_city = (data.get('from_city') or '').strip()
    to_city = (data.get('to_city') or '').strip()
    depart_date = (data.get('depart_date') or '').strip()
    return_date = (data.get('return_date') or '').strip()
    passengers = int(data.get('passengers') or 1)
    if not (name and email and from_city and to_city and depart_date):
        return jsonify(ok=False, error="Missing required fields"), 400
    con = get_con(); cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            pnr TEXT UNIQUE,
            name TEXT,
            email TEXT,
            from_city TEXT,
            to_city TEXT,
            depart_date TEXT,
            return_date TEXT,
            passengers INTEGER,
            created_at TEXT
        )
    """)
    pnr = ''.join(random.choices(string.ascii_uppercase+string.digits,k=6))
    cur.execute("""INSERT INTO bookings(pnr,name,email,from_city,to_city,depart_date,return_date,passengers,created_at)
                   VALUES (?,?,?,?,?,?,?,?,?)""",
                (pnr,name,email,from_city,to_city,depart_date,return_date,passengers,datetime.datetime.utcnow().isoformat()))
    con.commit(); con.close()
    return jsonify(ok=True, pnr=pnr)

@app.route('/api/status/<flight_no>')
def api_status(flight_no):
    con = get_con(); cur = con.cursor()
    cur.execute("SELECT flight_no,from_city,to_city,depart_time,arrive_time,status FROM flights WHERE flight_no=?", (flight_no.upper(),))
    row = cur.fetchone(); con.close()
    if not row:
        return jsonify(ok=False, error="not_found"), 404
    return jsonify(ok=True, flight={
        "flight_no": row[0],"from_city": row[1],"to_city": row[2],
        "depart_time": row[3],"arrive_time": row[4],"status": random.choice([row[5],"On Time","Delayed","Boarding","Landed"])
    })

@app.route('/api/bookings')
def api_bookings():
    con = get_con(); cur = con.cursor()
    cur.execute("SELECT pnr,name,email,from_city,to_city,depart_date,return_date,passengers,created_at FROM bookings ORDER BY id DESC LIMIT 100")
    rows = cur.fetchall(); con.close()
    bookings = [{"pnr":r[0],"name":r[1],"email":r[2],"from_city":r[3],"to_city":r[4],"depart_date":r[5],"return_date":r[6],"passengers":r[7],"created_at":r[8]} for r in rows]
    return jsonify(ok=True, bookings=bookings)

def open_browser():
    try:
        webbrowser.open_new("http://127.0.0.1:5000/")
    except:
        pass

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run(debug=False, host="0.0.0.0", port=5000)
