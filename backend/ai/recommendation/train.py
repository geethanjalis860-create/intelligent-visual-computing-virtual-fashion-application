import os
import sys
import joblib
import pandas as pd
from flask import Flask
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================
# Add backend folder to path
# ==========================
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
sys.path.insert(0, BASE_DIR)

import config
from database.db import mysql

# ==========================
# Flask App
# ==========================
app = Flask(__name__)

app.config["MYSQL_HOST"] = config.MYSQL_HOST
app.config["MYSQL_USER"] = config.MYSQL_USER
app.config["MYSQL_PASSWORD"] = config.MYSQL_PASSWORD
app.config["MYSQL_DB"] = config.MYSQL_DB
app.config["MYSQL_CURSORCLASS"] = "DictCursor"

mysql.init_app(app)


def train_model():
    with app.app_context():

        print("Connecting to MySQL...")

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT
                id,
                name,
                brand,
                description,
                color,
                gender,
                occasion,
                price,
                rating
            FROM products
        """)

        products = cursor.fetchall()

        cursor.close()

        if not products:
            print("No products found in database.")
            return

        df = pd.DataFrame(products)

        df.fillna("", inplace=True)

        df["features"] = (
            df["name"].astype(str) + " " +
            df["brand"].astype(str) + " " +
            df["description"].astype(str) + " " +
            df["color"].astype(str) + " " +
            df["gender"].astype(str) + " " +
            df["occasion"].astype(str)
        )

        print("Training AI Model...")

        vectorizer = TfidfVectorizer(stop_words="english")

        feature_matrix = vectorizer.fit_transform(df["features"])

        similarity = cosine_similarity(feature_matrix)

        save_folder = os.path.dirname(__file__)

        joblib.dump(df, os.path.join(save_folder, "products.pkl"))
        joblib.dump(vectorizer, os.path.join(save_folder, "vectorizer.pkl"))
        joblib.dump(similarity, os.path.join(save_folder, "model.pkl"))

        print("\n==============================")
        print(" AI Model Trained Successfully ")
        print("==============================")
        print("Total Products :", len(df))
        print("Saved Files:")
        print("products.pkl")
        print("vectorizer.pkl")
        print("model.pkl")


if __name__ == "__main__":
    try:
        train_model()
    except Exception as e:
        print("\nERROR:")
        print(e)