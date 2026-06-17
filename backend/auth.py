from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from database import get_connection

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        fullname = request.form["fullname"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = get_connection()
        cursor = conn.cursor()

        try:

            cursor.execute(
                """
                INSERT INTO users
                (fullname,email,password)
                VALUES(?,?,?)
                """,
                (
                    fullname,
                    email,
                    hashed_password
                )
            )

            conn.commit()

            flash(
                "Registration successful!",
                "success"
            )

            return redirect(
                url_for("auth.login")
            )

        except:

            flash(
                "Email already exists",
                "danger"
            )

        finally:
            conn.close()

    return render_template(
        "register.html"
    )


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_connection()

        user = conn.execute(
            """
            SELECT * FROM users
            WHERE email = ?
            """,
            (email,)
        ).fetchone()

        conn.close()

        if user and check_password_hash(
                user["password"],
                password):

            session["user_id"] = user["id"]
            session["user_name"] = user["fullname"]

            return redirect("/dashboard")

        flash(
            "Invalid credentials",
            "danger"
        )

    return render_template(
        "login.html"
    )


@auth_bp.route("/logout")
def logout():

    session.clear()

    return redirect("/")