from flask import Flask, render_template, request, redirect, session, jsonify
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = "secret123"

# MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["ticketApp"]
bookings = db["bookings"]

# Users
USERS = {
    "admin": {"password": "123", "role": "admin"},
    "user": {"password": "123", "role": "user"}
}

# -------- LOGIN --------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form["username"]
        p = request.form["password"]

        user = USERS.get(u)

        if user and user["password"] == p:
            session["user"] = u
            session["role"] = user["role"]

            return redirect("/home")

        else:
            return "Invalid Login ❌"

    return render_template("login.html")


# -------- HOME --------
@app.route("/home")
def home():
    if "user" not in session:
        return redirect("/")
    return render_template("index.html")


# -------- SEATS PAGE --------
@app.route("/seats")
def seats():
    if "user" not in session:
        return redirect("/")
    return render_template("seats.html")


# -------- GET BOOKED SEATS --------
@app.route("/getSeats", methods=["POST"])
def getSeats():
    show = request.json["show"]

    data = bookings.find({"show": show})
    booked = [d["seat"] for d in data]

    return jsonify(booked)


# -------- BOOK --------
@app.route("/book", methods=["POST"])
def book():
    data = request.json
    show = data["show"]
    seats = data["seats"]

    for s in seats:
        bookings.insert_one({
            "user": session["user"],
            "show": show,
            "seat": s
        })

    return jsonify({"message": "Booking Confirmed ✅"})


# -------- ADMIN (NOW OPEN FOR ALL LOGGED USERS) --------
@app.route("/admin")
def admin():
    if "user" not in session:
        return redirect("/")

    data = list(bookings.find({}, {"_id": 0}))
    return render_template("admin.html", data=data)


# -------- LOGOUT --------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# -------- RUN --------
if __name__ == "__main__":
    app.run(debug=True)