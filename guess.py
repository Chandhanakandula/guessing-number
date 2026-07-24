from flask import Flask, render_template, request, redirect, url_for, session
import random
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "number_guess_secret"

DATABASE = "leaderboard.db"


# ---------------- DATABASE ---------------- #

def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS leaderboard(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        attempts INTEGER,
        difficulty TEXT
    )
    """)

    conn.commit()
    conn.close()


init_db()


# ---------------- NEW GAME ---------------- #

def new_game(level):

    if level == "Easy":
        max_number = 50
        attempts = 10

    elif level == "Hard":
        max_number = 200
        attempts = 5

    else:
        level = "Medium"
        max_number = 100
        attempts = 7

    session["difficulty"] = level
    session["secret"] = random.randint(1, max_number)
    session["max_number"] = max_number
    session["attempts_left"] = attempts
    session["total_attempts"] = attempts
    session["history"] = []
    session["status"] = "playing"


# ---------------- LOGIN ---------------- #

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]

        difficulty = request.form["difficulty"]

        session["username"] = username

        session["games"] = 0

        session["wins"] = 0

        session["losses"] = 0

        new_game(difficulty)

        return redirect(url_for("game"))

    return render_template("login.html")


# ---------------- GAME ---------------- #

@app.route("/game", methods=["GET", "POST"])
def game():

    if "username" not in session:
        return redirect(url_for("login"))

    message = ""

    if request.method == "POST":

        try:

            guess = int(request.form["guess"])

            session["history"].append(guess)

            session["attempts_left"] -= 1

            secret = session["secret"]

            if guess == secret:

                session["wins"] += 1

                session["games"] += 1

                used = session["total_attempts"] - session["attempts_left"]

                conn = sqlite3.connect(DATABASE)
                cursor = conn.cursor()

                cursor.execute(
                    "INSERT INTO leaderboard(username,attempts,difficulty) VALUES(?,?,?)",
                    (session["username"], used, session["difficulty"])
                )

                conn.commit()
                conn.close()

                return render_template(
                    "winner.html",
                    username=session["username"],
                    attempts=used,
                    number=secret
                )

            elif guess < secret:

                if secret - guess <= 5:
                    message = "Too Low 🔥 Very Close!"
                else:
                    message = "Too Low"

            else:

                if guess - secret <= 5:
                    message = "Too High 🔥 Very Close!"
                else:
                    message = "Too High"

            if session["attempts_left"] == 0:

                session["games"] += 1

                session["losses"] += 1

                return render_template(
                    "gameover.html",
                    number=secret
                )

        except:

            message = "Please enter a valid number."

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
        "SELECT username,attempts,difficulty FROM leaderboard ORDER BY attempts ASC LIMIT 5"
    )

    leaderboard = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        username=session["username"],
        difficulty=session["difficulty"],
        max_number=session["max_number"],
        attempts=session["attempts_left"],
        total=session["total_attempts"],
        history=session["history"],
        message=message,
        games=session["games"],
        wins=session["wins"],
        losses=session["losses"],
        leaderboard=leaderboard
    )


# ---------------- PLAY AGAIN ---------------- #

@app.route("/playagain", methods=["POST"])
def playagain():

    level = session["difficulty"]

    new_game(level)

    return redirect(url_for("game"))


# ---------------- LOGOUT ---------------- #

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


# ---------------- RUN ---------------- #

if __name__ == "__main__":

    app.run(debug=True)