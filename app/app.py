from flask import Flask, request, render_template, redirect

app = Flask(__name__)

# Temporary demo user. On Day 2 this becomes a hashed password.
USERS = {"admin": "admin123"}


@app.route("/")
def home():
    return redirect("/login")


@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        if USERS.get(username) == password:
            message = f"Welcome, {username}!"
        else:
            message = "Invalid username or password"
    return render_template("login.html", message=message)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)