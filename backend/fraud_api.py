from flask import (
    Blueprint,
    request,
    render_template
)

from database import get_connection
from models import fraud_model

fraud_bp = Blueprint(
    "fraud",
    __name__
)


@fraud_bp.route(
    "/analyze",
    methods=["POST"]
)
def analyze():

    amount = float(
        request.form["amount"]
    )

    location = request.form["location"]

    device = request.form["device"]

    payment_method = request.form[
        "payment_method"
    ]

    prediction, probability = (
        fraud_model.predict(amount)
    )

    risk_score = round(
        probability * 100,
        2
    )

    result = (
        "Fraud"
        if prediction == 1
        else "Genuine"
    )

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO transactions
        (
        amount,
        location,
        device,
        payment_method,
        risk_score,
        prediction
        )
        VALUES(?,?,?,?,?,?)
        """,
        (
            amount,
            location,
            device,
            payment_method,
            risk_score,
            result
        )
    )

    conn.commit()
    conn.close()

    return render_template(
        "result.html",
        amount=amount,
        risk_score=risk_score,
        result=result
    )