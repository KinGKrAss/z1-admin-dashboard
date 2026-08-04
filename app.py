from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import requests

app = Flask(__name__)
DB_NAME = "edelmetalle.db"


def get_live_prices():
    """
    Holt aktuelle Edelmetallpreise (pro Gramm in EUR).
    Verwendet GoldAPI (kostenloser Endpunkt) mit Fallback-Werten.
    """
    try:
        # Metal prices in USD/troy oz via public API
        res = requests.get(
            "https://api.metals.live/v1/spot",
            timeout=5
        )
        if res.status_code == 200:
            data = res.json()
            # metals.live returns list of dicts: [{"gold": 1900}, ...]
            spot = {}
            for entry in data:
                spot.update(entry)
            usd_eur_res = requests.get(
                "https://api.exchangerate-api.com/v4/latest/USD",
                timeout=5
            )
            usd_to_eur = 0.92
            if usd_eur_res.status_code == 200:
                usd_to_eur = usd_eur_res.json().get("rates", {}).get("EUR", 0.92)
            troy_oz_to_g = 31.1035
            gold_usd_oz = spot.get("gold", 2150)
            silver_usd_oz = spot.get("silver", 27)
            return {
                "gold_per_g": round(gold_usd_oz * usd_to_eur / troy_oz_to_g, 4),
                "silver_per_g": round(silver_usd_oz * usd_to_eur / troy_oz_to_g, 4),
            }
    except Exception:
        pass
    # Fallback
    return {"gold_per_g": 68.50, "silver_per_g": 0.85}


def init_db():
    """Erstellt die Datenbank und trägt die realen Bestände ein."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            metal TEXT NOT NULL,
            category TEXT NOT NULL,
            name TEXT NOT NULL,
            weight_gram REAL NOT NULL,
            quantity INTEGER NOT NULL,
            buy_price REAL NOT NULL
        )
    ''')

    cursor.execute("SELECT COUNT(*) FROM inventory")
    if cursor.fetchone()[0] == 0:
        real_items = [
            ('Gold', 'Münze', '12 g Goldmark 1 DM 2001', 12.0, 1, 1291.50),
            ('Gold', 'Barren', '5 g Kinebar® Goldbarren Heraeus', 5.0, 1, 416.50),
            ('Gold', 'Barren', '5 g Gold Tafelbarren (Valcambi)', 5.0, 1, 453.45),
            ('Silber', 'Barren', '1 Unze Silberbarren Royal Mint Coronation', 31.1, 1, 44.27),
        ]
        cursor.executemany('''
            INSERT INTO inventory (metal, category, name, weight_gram, quantity, buy_price)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', real_items)
        conn.commit()
    conn.close()


@app.route('/')
def dashboard():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, metal, category, name, weight_gram, quantity, buy_price FROM inventory")
    items = cursor.fetchall()
    conn.close()

    prices = get_live_prices()

    total_gold_weight = 0.0
    total_silver_weight = 0.0
    total_buy_price = 0.0
    processed_items = []

    for item in items:
        item_id, metal, cat, name, weight, qty, buy_p = item
        total_weight = weight * qty
        total_buy_price += buy_p

        price_per_g = prices['gold_per_g'] if metal == 'Gold' else prices['silver_per_g']
        current_value = round(total_weight * price_per_g, 2)

        if metal == 'Gold':
            total_gold_weight += total_weight
        else:
            total_silver_weight += total_weight

        processed_items.append({
            'id': item_id,
            'metal': metal,
            'category': cat,
            'name': name,
            'weight_gram': weight,
            'quantity': qty,
            'buy_price': buy_p,
            'current_value': current_value,
        })

    total_current_value = round(
        (total_gold_weight * prices['gold_per_g']) +
        (total_silver_weight * prices['silver_per_g']), 2
    )
    pnl = round(total_current_value - total_buy_price, 2)

    return render_template(
        'dashboard.html',
        items=processed_items,
        gold_weight=total_gold_weight,
        silver_weight=total_silver_weight,
        total_buy_price=round(total_buy_price, 2),
        total_current_value=total_current_value,
        pnl=pnl,
        gold_price=prices['gold_per_g'],
        silver_price=prices['silver_per_g'],
    )


@app.route('/add', methods=['POST'])
def add_item():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO inventory (metal, category, name, weight_gram, quantity, buy_price)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        request.form['metal'],
        request.form['category'],
        request.form['name'],
        float(request.form['weight_gram']),
        int(request.form['quantity']),
        float(request.form['buy_price']),
    ))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))


@app.route('/delete/<int:item_id>')
def delete_item(item_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM inventory WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
