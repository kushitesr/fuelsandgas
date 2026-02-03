from flask import Flask, request, jsonify, send_from_directory
import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, 'fuels.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            port TEXT,
            supplier TEXT,
            product TEXT,
            month TEXT,
            status TEXT,
            details TEXT,
            created_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

app = Flask(__name__, static_folder='.')
init_db()

@app.route('/')
def index():
    return send_from_directory(BASE_DIR, 'fuels.html')

@app.route('/options')
def options():
    # Return the lists used to populate selects. Modify as needed.
    data = {
        'ports': ['Dar Es Salaam', 'Mbea', 'Nakala'],
        'suppliers': ['Oil Com (exchange, plats, FOB)', 'MCCL (exchange, plats, FOB)', 'Other (exchange, plats, FOB)'],
        'products': ['petrol', 'diesel', 'paraffin'],
        'months': ['January','February','March','April','May','June','July','August','September','October','November','December'],
        'status': ['Pending','Delivered','Cancelled']
    }
    return jsonify(data)

@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json() or {}
    port = data.get('port')
    supplier = data.get('supplier')
    product = data.get('product')
    month = data.get('month')
    status = data.get('status')
    details = data.get('details')

    if not (port and supplier and product and month and status):
        return jsonify({'success': False, 'error': 'Missing fields'}), 400

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO entries (port, supplier, product, month, status, details, created_at) VALUES (?,?,?,?,?,?,?)',
              (port, supplier, product, month, status, details, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()
    return jsonify({'success': True})

@app.route('/list')
def list_entries():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, port, supplier, product, month, status, details, created_at FROM entries ORDER BY id DESC')
    rows = c.fetchall()
    conn.close()
    entries = []
    for r in rows:
        entries.append({
            'id': r[0],
            'port': r[1],
            'supplier': r[2],
            'product': r[3],
            'month': r[4],
            'status': r[5],
            'details': r[6],
            'created_at': r[7]
        })
    return jsonify(entries)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
