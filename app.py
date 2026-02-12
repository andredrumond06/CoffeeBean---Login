from flask import Flask, render_template, request
import re

app = Flask(__name__)

EMAIL_REGEX = r"^[A-Za-z0-9!#$%&'*+/=?^_`{|}~.-]{1,64}@[A-Za-z0-9.-]{1,128}$"

SPECIAL_CHARS = "!@#$%^&*()_+-=[]{}|;:',.<>?/"

def validate_email(email):
    return re.match(EMAIL_REGEX, email)

def validate_password(password):
    if len(password) < 10 or len(password) > 128:
        return False

    digits = sum(c.isdigit() for c in password)
    upper = sum(c.isupper() for c in password)
    lower = sum(c.islower() for c in password)
    special = sum(c in SPECIAL_CHARS for c in password)

    return digits >= 2 and upper >= 2 and lower >= 2 and special >= 2

@app.route("/")
def home():
    return render_template("index.html", message="")

@app.route("/validate", methods=["POST"])
def validate():
    email = request.form["email"]
    password = request.form["password"]
    print(email, password)

    email_ok = validate_email(email)
    pass_ok = validate_password(password)

    if email_ok and pass_ok:
        msg = "✅ Email e senha válidos!"
    else:
        msg = ""
        if not email_ok:
            msg += "❌ Email inválido. "
        if not pass_ok:
            msg += "❌ Senha inválida."

    return render_template("index.html", message=msg)

if __name__ == "__main__":
    app.run(debug=True)