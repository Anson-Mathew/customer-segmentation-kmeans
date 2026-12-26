
from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
import pickle

from csv import writer
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "mod.pkl"
DATA_PATH = BASE_DIR / "real_data.csv"
IMAGE_DIR = BASE_DIR / "static" / "images"

# Load trained model
with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Customer prediction
@app.route("/after", methods=["GET", "POST"])
def after():

    if request.method == "POST":

        income = request.form.get("income")
        spend_score = request.form.get("spendScore")
        age = request.form.get("inpAge")
        name = request.form.get("inpName")

        male = 1 if request.form.get("male") == "1" else 0
        female = 1 if request.form.get("female") == "1" else 0

        # Preserve the original behaviour if both are selected
        if female == 1:
            male = 0

        # Predict customer cluster
        customer_data = np.array(
            [[float(income), float(spend_score)]],
            dtype=float
        )

        prediction = model.predict(customer_data)
        cluster = int(prediction[0])

        # Save customer details
        record = [
            name,
            age,
            income,
            spend_score,
            male,
            female,
            cluster
        ]

        with open(DATA_PATH, "a", newline="") as file:
            writer_object = writer(file)
            writer_object.writerow(record)

        return render_template("after.html", data=cluster)

    return render_template("index.html")


# Gender distribution
@app.route("/piechart")
def gender_dist():

    if not DATA_PATH.exists():
        return "No customer records available yet."

    df = pd.read_csv(DATA_PATH)

    male_count = pd.to_numeric(
        df["Male"], errors="coerce"
    ).fillna(0).sum()

    female_count = pd.to_numeric(
        df["Female"], errors="coerce"
    ).fillna(0).sum()

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(6, 6))

    if male_count + female_count > 0:
        plt.pie(
            [female_count, male_count],
            labels=["FEMALE", "MALE"],
            autopct="%1.1f%%"
        )
    else:
        plt.text(0.5, 0.5, "No gender data available",
                 ha="center", va="center")

    plt.title("Customer Gender Distribution")

    image_path = IMAGE_DIR / "new_plot.png"
    plt.savefig(image_path, bbox_inches="tight")
    plt.close()

    return render_template(
        "piechart.html",
        name="new_plot",
        url="/static/images/new_plot.png",
        dataf=int(female_count),
        datam=int(male_count)
    )


# Customer cluster analysis
@app.route("/splot")
def clusters():

    if not DATA_PATH.exists():
        return "No customer records available yet."

    df = pd.read_csv(DATA_PATH)

    cluster_counts = (
        pd.to_numeric(df["Cluster"], errors="coerce")
        .value_counts()
        .reindex(range(5), fill_value=0)
    )

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))

    sns.barplot(
        x=cluster_counts.index,
        y=cluster_counts.values
    )

    plt.title("Customer Distribution Across Clusters")
    plt.xlabel("Customer Cluster")
    plt.ylabel("Number of Customers")

    image_path = IMAGE_DIR / "study.png"
    plt.savefig(image_path, bbox_inches="tight")
    plt.close()

    return render_template(
        "barplot.html",
        name="study",
        url="/static/images/study.png",
        dataa=int(cluster_counts[0]),
        datab=int(cluster_counts[1]),
        datac=int(cluster_counts[2]),
        datad=int(cluster_counts[3]),
        datae=int(cluster_counts[4])
    )


if __name__ == "__main__":
    app.run(port=5001, debug=True)
