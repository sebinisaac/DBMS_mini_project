from flask import Flask, render_template
from config import get_db

app = Flask(__name__)

@app.route("/")
def home():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM revenue_summary")
    data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("dashboard.html", data=data)

if __name__ == "__main__":
    app.run(debug=True)