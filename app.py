from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# DB Init
def init_db():
    conn = sqlite3.connect('threat_data.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS threats
                 (id INTEGER PRIMARY KEY,
                  ioc TEXT,
                  type TEXT,
                  source TEXT,
                  description TEXT)''')
    conn.commit()
    conn.close()

init_db()

# Routes
@app.route('/')
def index():
    conn = sqlite3.connect('threat_data.db')
    threats = conn.execute("SELECT * FROM threats").fetchall()
    conn.close()
    return render_template('index.html', threats=threats)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        ioc = request.form['ioc']
        ioc_type = request.form['type']
        source = request.form['source']
        description = request.form['description']

        conn = sqlite3.connect('threat_data.db')
        conn.execute("INSERT INTO threats (ioc, type, source, description) VALUES (?, ?, ?, ?)",
                     (ioc, ioc_type, source, description))
        conn.commit()
        conn.close()
        return redirect('/')
    return render_template('add.html')

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q', '')
    conn = sqlite3.connect('threat_data.db')
    results = conn.execute("SELECT * FROM threats WHERE ioc LIKE ?", ('%' + query + '%',)).fetchall()
    conn.close()
    return render_template('search.html', results=results, query=query)

if __name__ == '__main__':
    app.run(debug=True)