from flask import Flask, render_template, request, redirect
from db import get_connection

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/add_victim', methods=['GET', 'POST'])
def add_victim():
    if request.method == 'POST':
        name = request.form['name']
        nid = request.form['nid']
        district = request.form['district']
        disaster = request.form['disaster']
        family = request.form['family']
        damage = request.form['damage']

        conn = get_connection()
        conn.execute("""
            INSERT INTO Victims (Name, NID, District, DisasterType, FamilyMembers, DamageLevel)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, nid, district, disaster, family, damage))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add_victim.html')

@app.route('/add_item', methods=['GET', 'POST'])
def add_item():
    if request.method == 'POST':
        name = request.form['name']
        quantity = request.form['quantity']
        expiry = request.form['expiry']

        conn = get_connection()
        conn.execute("""
            INSERT INTO ReliefItems (ItemName, QuantityAvailable, ExpiryDate)
            VALUES (?, ?, ?)
        """, (name, quantity, expiry))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add_item.html')

@app.route('/report')
def report():
    conn = get_connection()
    # SQLite এ Group By ব্যবহার করে রিপোর্ট
    data = conn.execute("SELECT District, COUNT(VictimID) FROM Victims GROUP BY District").fetchall()
    conn.close()
    return render_template('report.html', data=data)

@app.route('/distribute', methods=['GET', 'POST'])
def distribute():
    conn = get_connection()
    if request.method == 'POST':
        victim_id = request.form['victim_id']
        item_id = request.form['item_id']
        qty = int(request.form['quantity'])

        conn.execute("INSERT INTO Distribution (VictimID, ItemID, QuantityGiven) VALUES (?, ?, ?)", 
                   (victim_id, item_id, qty))
        conn.execute("UPDATE ReliefItems SET QuantityAvailable = QuantityAvailable - ? WHERE ItemID = ?", 
                   (qty, item_id))
        conn.commit()
        conn.close()
        return redirect('/')

    victims = conn.execute("SELECT VictimID, Name FROM Victims").fetchall()
    items = conn.execute("SELECT ItemID, ItemName, QuantityAvailable FROM ReliefItems").fetchall()
    conn.close()
    return render_template('distribute.html', victims=victims, items=items)

@app.route('/history')
def history():
    conn = get_connection()
    records = conn.execute("""
        SELECT d.DistributionID, v.Name, r.ItemName, d.QuantityGiven, 
               strftime('%d-%m-%Y', d.Date) as DistDate, 
               strftime('%H:%M:%S', d.Date) as DistTime,
               r.QuantityAvailable
        FROM Distribution d
        JOIN Victims v ON d.VictimID = v.VictimID
        JOIN ReliefItems r ON d.ItemID = r.ItemID
        ORDER BY d.Date DESC
    """).fetchall()
    conn.close()
    return render_template('history.html', records=records)

if __name__ == '__main__':
    app.run(debug=False) # প্রফেশনাল ক্ষেত্রে debug=False রাখা ভালো