"""RPS-001: Rock, Paper, Scissors with user accounts and private history."""

import os
import random
import sqlite3
from functools import wraps
from pathlib import Path

from flask import Flask, render_template, request, redirect, url_for, session, g, flash
from werkzeug.security import generate_password_hash, check_password_hash

import game

app = Flask(__name__)
app.secret_key = os.environ.get(
    "SECRET_KEY", "local-development-key-change-before-deployment"
)

app.config["DATABASE"] = str(Path(app.instance_path) / "rps.sqlite3")

MOVES = {"rock": "✊", "paper": "✋", "scissors": "✌"}

RESULTS = {
    "win": ("You win!", "Nice move. Ready for another round?"),
    "lose": ("Computer wins", "A rematch is one click away."),
    "tie": ("It’s a tie", "Great minds think alike. Try again?"),
}


# DATABASE CONNECTION


def get_db():
    """Open and return the application's database connection."""
    if "db" not in g:
        Path(app.instance_path).mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(_error=None):
    """Close the database connection when the application context ends."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the database tables if they do not already exist."""
    db = get_db()

    db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS game_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            player_move TEXT NOT NULL,
            computer_move TEXT NOT NULL,
            outcome TEXT NOT NULL,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
    """)

    db.commit()


with app.app_context():
    init_db()


# LOGIN PROTECTION


def login_required(view):
    """Require users to sign in before accessing a protected view."""

    @wraps(view)
    def wrapped_view(**kwargs):
        """Check authentication before calling the protected view."""
        if "user_id" not in session:
            flash("Please sign in to access that page.")
            return redirect(url_for("login"))
        return view(**kwargs)

    return wrapped_view


# MAIN GAME


@app.route("/", methods=["GET", "POST"])
def index():
    """Handle game rounds and save signed-in users' results."""
    player = computer = outcome = None
    unfinished = False
    error = None

    if request.method == "GET":
        try:
            game.determine_winner("rock", "rock")
        except NotImplementedError:
            unfinished = True

    if request.method == "POST":
        player = request.form.get("move")

        if player not in MOVES:
            error = "Choose Rock, Paper, or Scissors to play."
            player = None
        else:
            computer = random.choice(tuple(MOVES))

            try:
                outcome = game.determine_winner(player, computer)
            except NotImplementedError:
                unfinished = True

            if outcome is not None and "user_id" in session:
                db = get_db()

                db.execute(
                    """
                    INSERT INTO game_history
                    (user_id, player_move, computer_move, outcome)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        session["user_id"],
                        player,
                        computer,
                        outcome,
                    ),
                )
                db.commit()

    return render_template(
        "index.html",
        moves=MOVES,
        player=player,
        computer=computer,
        outcome=outcome,
        result=RESULTS[outcome] if outcome is not None else None,
        unfinished=unfinished,
        error=error,
    ), (400 if error else 200)


# REGISTER


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register a new user account and start the user's session."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if len(username) < 3 or len(password) < 8:
            flash("Username must have at least 3 characters and password at least 8.")
            return render_template("register.html")

        db = get_db()

        try:
            cursor = db.execute(
                """
                INSERT INTO users (username, password_hash)
                VALUES (?, ?)
                """,
                (username, generate_password_hash(password)),
            )
            db.commit()

        except sqlite3.IntegrityError:
            flash("That username is already taken.")
            return render_template("register.html")

        session.clear()
        session["user_id"] = cursor.lastrowid
        session["username"] = username

        return redirect(url_for("index"))

    return render_template("register.html")


# LOGIN


@app.route("/login", methods=["GET", "POST"])
def login():
    """Authenticate a user and start their session."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = (
            get_db()
            .execute(
                "SELECT * FROM users WHERE username = ?",
                (username,),
            )
            .fetchone()
        )

        if user is None or not check_password_hash(user["password_hash"], password):
            flash("Incorrect username or password.")
            return render_template("login.html")

        session.clear()
        session["user_id"] = user["id"]
        session["username"] = user["username"]

        return redirect(url_for("index"))

    return render_template("login.html")


# LOGOUT


@app.route("/logout")
def logout():
    """End the current user's session."""
    session.clear()
    flash("You have signed out.")
    return redirect(url_for("index"))


# PRIVATE GAME HISTORY


@app.route("/history")
@login_required
def history():
    """Display the signed-in user's private game history."""
    records = (
        get_db()
        .execute(
            """
        SELECT *
        FROM game_history
        WHERE user_id = ?
        ORDER BY created_at DESC, id DESC
        """,
            (session["user_id"],),
        )
        .fetchall()
    )

    return render_template("history.html", records=records)


# ACCOUNT SETTINGS


@app.route("/account", methods=["GET", "POST"])
@login_required
def account():
    """Display and update the signed-in user's account settings."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()

        if len(username) < 3:
            flash("Username must contain at least 3 characters.")
            return render_template("account.html")

        try:
            get_db().execute(
                "UPDATE users SET username = ? WHERE id = ?",
                (username, session["user_id"]),
            )
            get_db().commit()

        except sqlite3.IntegrityError:
            flash("That username is already taken.")
            return render_template("account.html")

        session["username"] = username
        flash("Your account was updated.")

        return redirect(url_for("account"))

    return render_template("account.html")


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=int(os.environ.get("PORT", 5050)),
        debug=False,
    )
