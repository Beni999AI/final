from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session, login_required
from werkzeug.security import check_password_hash, generate_password_hash
import datetime



app = Flask(__name__)

#sql database
db = SQL("sqlite:///inventory.db")

#cookies
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.after_request
def after_request(response):
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

@app.route("/")
@login_required
def index():
    user_id = session["user_id"]
    row = db.execute("SELECT * FROM users WHERE user_id = ?", user_id)
    Username = row[0]["username"]
    product_names = []
    quantity = []
    price_of_product = []
    combined_cost = []
    product_query = db.execute("SELECT * FROM products WHERE user_id = ?", user_id)

    for i in product_query:
        product_names.append(i["name"])
        quantity.append(i["quantity"])
        price_of_product.append(i["price"])
        combined_cost.append(i["price"] * i["quantity"])

    table_data = []
    for i in range(len(product_names)):
        table_data.append({
            "product_name": product_names[i],
            "quantity": quantity[i],
            "price_of_product": price_of_product[i],
            "combined_cost": combined_cost[i]
        })
    return render_template("index.html", Username=Username, table_data=table_data)


@app.route("/login", methods=['POST', 'GET'])
def login():
    session.clear()

    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")

        if not username:
            flash("Must provide username", "error")
            return render_template("login.html")

        if not password:
            flash("Must provide password", "error")
            return render_template("login.html")

        rows = db.execute("SELECT * FROM users WHERE username = ?", username)

        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], password):
            flash("Invalid username and/or password", "error")
            return render_template("login.html")

        session["user_id"] = rows[0]["user_id"]

        return redirect("/")
    return render_template("login.html")


@app.route("/register", methods=['POST', 'GET'])
def register():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not username:
            flash("Must provide username", "error")
            return render_template("register.html")

        if not password:
            flash("Must provide password", "error")
            return render_template("register.html")

        if password != confirmation:
            flash("Passwords do not match", "error")
            return render_template("register.html")

        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        if len(rows) > 0:
            flash("Username already taken", "error")
            return render_template("register.html")

        hash_pw = generate_password_hash(password)

        db.execute("INSERT INTO users (username, hash) VALUES(?, ?)", username, hash_pw)

        flash("Registered successfully! Please log in.", "success")
        return redirect("/login")
    return render_template("register.html")


