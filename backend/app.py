from flask import (
    Flask,
    render_template
)

from config import SECRET_KEY

from database import (
    init_db,
    get_connection
)

from auth import auth_bp
from fraud_api import fraud_bp

app = Flask(
    __name__,
    template_folder=
    "../frontend/templates",
    static_folder=
    "../frontend/static"
)

app.secret_key = SECRET_KEY

app.register_blueprint(auth_bp)
app.register_blueprint(fraud_bp)


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/dashboard")
def dashboard():

    conn = get_connection()

    transactions = conn.execute(
        """
        SELECT *
        FROM transactions
        ORDER BY id DESC
        """
    ).fetchall()

    total = len(transactions)

    fraud_count = len(
        [
            t
            for t in transactions
            if t["prediction"] == "Fraud"
        ]
    )

    genuine_count = (
        total - fraud_count
    )

    conn.close()

    return render_template(
        "dashboard.html",
        total=total,
        fraud_count=fraud_count,
        genuine_count=genuine_count,
        transactions=transactions
    )


@app.route("/transaction")
def transaction():

    return render_template(
        "transaction.html"
    )


@app.route("/history")
def history():

    conn = get_connection()

    transactions = conn.execute(
        """
        SELECT *
        FROM transactions
        ORDER BY id DESC
        """
    ).fetchall()

    conn.close()

    return render_template(
        "history.html",
        transactions=transactions
    )


if __name__ == "__main__":

    init_db()

    app.run(
        debug=True
    ) 