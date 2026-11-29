from flask import Blueprint, request, jsonify
from database.db import mysql

occasion_bp = Blueprint("occasion", __name__)


@occasion_bp.route("/occasion-outfit", methods=["POST"])
def occasion_outfit():

    try:
        data = request.get_json()

        if not data or not data.get("occasion"):
            return jsonify({
                "status": "error",
                "message": "Occasion is required"
            }), 400

        occasion = data["occasion"].strip().lower()

        cursor = mysql.connection.cursor()

        cursor.execute("""
            SELECT
                id,
                name,
                brand,
                description,
                image,
                price,
                discount,
                stock,
                color,
                size,
                gender,
                occasion,
                rating
            FROM products
            WHERE LOWER(TRIM(occasion)) = %s
            ORDER BY rating DESC
        """, (occasion,))

        products = cursor.fetchall()

        cursor.close()

        return jsonify({
            "status": "success",
            "occasion": occasion,
            "recommendations": products
        }), 200

    except Exception as e:

        print("Occasion Recommendation Error:", e)

        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500