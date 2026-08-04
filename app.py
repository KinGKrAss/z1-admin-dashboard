from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DB_NAME = "dashboard.db"

def init_db():
    """Erstellt die Datenbank und Beispieldaten, falls sie noch nicht existiert."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            status TEXT NOT NULL
        )
    ''')

    # Prüfen, ob bereits Daten vorhanden sind, sonst Testdaten einfügen
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.executemany('''
            INSERT INTO users (name, email, status) VALUES (?, ?, ?)
        ''', [
            ('Max Mustermann', 'max@example.com', 'Aktiv'),
            ('Erika Musterfrau', 'erika@example.com', 'Ausstehend'),
            ('John Doe', 'john@example.com', 'Inaktiv')
        ])
    conn.commit()
    conn.close()

@app.route('/')
def dashboard():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Nutzer auslesen
    cursor.execute("SELECT id, name, email, status FROM users")
    users = cursor.fetchall()

    # Metriken für die Karten berechnen
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM users WHERE status = 'Aktiv'")
    active_users = cursor.fetchone()[0]

    conn.close()

    return render_template('dashboard.html',
                           users=users,
                           total_users=total_users,
                           active_users=active_users)

@app.route('/add_user', methods=['POST'])
def add_user():
    name = request.form.get('name')
    email = request.form.get('email')
    status = request.form.get('status', 'Aktiv')

    if name and email:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name, email, status) VALUES (?, ?, ?)", (name, email, status))
        conn.commit()
        conn.close()

    return redirect(url_for('dashboard'))

@app.route('/delete/<int:user_id>')
def delete_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
