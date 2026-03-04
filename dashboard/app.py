from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE_DIR, "output", "leads.csv")


def load_leads():
    df = pd.read_csv(DATA_FILE)
    return df.to_dict(orient="records")


@app.route("/")
def dashboard():

    leads = load_leads()

    return render_template(
        "index.html",
        leads=leads,
        lead_count=len(leads)
    )


@app.route("/approve", methods=["POST"])
def approve():

    data = request.json
    business = data["business"]

    print("Approved Lead:", business)

    return jsonify({"status": "approved"})


@app.route("/reject", methods=["POST"])
def reject():

    data = request.json
    business = data["business"]

    print("Rejected Lead:", business)

    return jsonify({"status": "rejected"})


if __name__ == "__main__":
    app.run(debug=True)