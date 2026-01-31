
from flask import Flask, render_template, request

import re

app = Flask(__name__)

def load_common_passwords():

    with open("common_passwords.txt", "r") as f:

        return set(p.strip() for p in f.readlines())

COMMON_PASSWORDS = load_common_passwords()

def check_password_strength(password):

    score = 0

    feedback = []

    if len(password) >= 12:

        score += 25

    else:

        feedback.append("Use at least 12 characters.")

    if re.search(r"[A-Z]", password):

        score += 15

    else:

        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):

        score += 15

    else:

        feedback.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):

        score += 20

    else:

        feedback.append("Add numbers.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):

        score += 25

    else:

        feedback.append("Add special characters.")

    return score, feedback

def strength_label(score):

    if score < 40:

        return "WEAK"

    elif score < 70:

        return "MEDIUM"

    else:

        return "STRONG"

@app.route("/", methods=["GET", "POST"])

def index():

    result = None

    if request.method == "POST":

        password = request.form.get("password")

        if password.lower() in COMMON_PASSWORDS:

            result = {

                "score": 0,

                "label": "WEAK",

                "feedback": ["This password is too common."]

            }

        else:

            score, feedback = check_password_strength(password)

            result = {

                "score": score,

                "label": strength_label(score),

                "feedback": feedback

            }

    return render_template("index.html", result=result)

#for local testing only
