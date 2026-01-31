from flask import Flask, render_template, request
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

# DASHBOARD
@app.route("/campaign")
def dashboard():
    return render_template("campaign.html")

# CAMPAIGN AI
@app.route("/campaign-form", methods=["GET", "POST"])
def campaign_form():
    if request.method == "POST":
        product = request.form["product"]
        audience = request.form["audience"]
        platform = request.form["platform"]

        prompt = f"""
        Create a marketing campaign strategy with:
        ## Campaign Overview
        ## Content Strategy
        ## Visual Identity
        ## Engagement Strategy
        ## Advertising Strategy
        ## Budget Allocation

        Product: {product}
        Audience: {audience}
        Platform: {platform}
        """

        chat = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        result = chat.choices[0].message.content.replace("\n", "<br>")
        return render_template("result.html", title="Campaign Strategy", result=result)

    return render_template("campaign_form.html")

# PITCH AI
@app.route("/pitch", methods=["GET", "POST"])
def pitch():
    if request.method == "POST":
        product = request.form["product"]
        customer = request.form["customer"]

        prompt = f"""
        Create a professional sales pitch with:
        ## Introduction
        ## Customer Problem
        ## Solution
        ## Benefits
        ## Call to Action

        Product: {product}
        Customer: {customer}
        """

        chat = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        result = chat.choices[0].message.content.replace("\n", "<br>")
        return render_template("result.html", title="Sales Pitch", result=result)

    return render_template("pitch_form.html")

# LEAD AI
@app.route("/lead", methods=["GET", "POST"])
def lead():
    if request.method == "POST":
        name = request.form["name"]
        budget = request.form["budget"]
        need = request.form["need"]

        prompt = f"""
        Qualify this lead and give:
        ## Lead Profile
        ## Lead Score
        ## Buying Intent
        ## Recommendation

        Name: {name}
        Budget: {budget}
        Need: {need}
        """

        chat = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )

        result = chat.choices[0].message.content.replace("\n", "<br>")
        return render_template("result.html", title="Lead Qualification", result=result)

    return render_template("lead_form.html")

if __name__ == "__main__":
    app.run(debug=True)
