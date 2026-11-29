from database.db import mysql
import MySQLdb.cursors
import html
import re


EXCLUDED_OCCASIONS = (
    "wedding",
    "party",
    "formal",
    "office",
    "business",
    "festive",
    "festival",
    "ethnic",
    "traditional",
    "reception",
    "ceremony",
)

WEATHER_KEYWORDS = {
    "rainy": (
        "rain",
        "rainy",
        "waterproof",
        "water resistant",
        "raincoat",
        "rain jacket",
        "poncho",
    ),
    "snow": (
        "snow",
        "snowy",
        "winter",
        "snow jacket",
        "snow coat",
        "insulated",
        "thermal",
        "heavy jacket",
        "wool coat",
    ),
    "winter": (
        "winter",
        "jacket",
        "coat",
        "sweater",
        "hoodie",
        "wool",
        "thermal",
        "warm",
        "fleece",
    ),
    "sunny": (
        "summer",
        "sunny",
        "hot weather",
        "hot day",
        "lightweight",
        "breathable",
        "cotton",
        "linen",
        "t shirt",
        "tshirt",
        "tank top",
        "shorts",
        "summer dress",
        "casual shirt",
    ),
    "cloudy": (
        "cloudy",
        "cloudy weather",
        "light jacket",
        "lightweight jacket",
        "casual shirt",
        "casual jeans",
        "hoodie",
    ),
    "clear": (
        "clear weather",
        "clear day",
        "summer",
        "lightweight",
        "breathable",
        "cotton",
        "linen",
        "t shirt",
        "tshirt",
        "casual shirt",
        "shorts",
        "summer dress",
    ),
}


def _normalize_product_text(value):
    """Normalize product text while retaining words used by weather matching."""
    if value is None:
        return ""

    if isinstance(value, bytes):
        value = value.decode("utf-8", errors="replace")

    text = html.unescape(str(value))
    text = re.sub(r"<[^>]*>", " ", text)
    text = re.sub(r"[^a-zA-Z0-9]+", " ", text).casefold()
    return " ".join(text.split())


def _contains_phrase(text, phrases):
    """Match complete words/phrases, avoiding accidental partial-word matches."""
    padded_text = f" {text} "
    return any(
        f" {_normalize_product_text(phrase)} " in padded_text
        for phrase in phrases
    )


def weather_recommend(weather_condition):
    """
    Recommend products based on weather condition.
    Avoid unrelated occasions such as wedding, party and formal wear.
    """

    weather_condition = str(
        weather_condition or ""
    ).strip().lower()

    if not weather_condition:
        return []

    try:
        cursor = mysql.connection.cursor(
            MySQLdb.cursors.DictCursor
        )

        cursor.execute("""
            SELECT
                id,
                category_id,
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
            WHERE stock > 0
        """)

        products = cursor.fetchall()
        cursor.close()

        recommendations = []
        weather_keywords = WEATHER_KEYWORDS.get(weather_condition, ())

        for product in products:
            # Use the complete SQL description along with name and occasion.
            # Description values may contain mixed case, HTML, or line breaks.
            searchable_text = " ".join(
                _normalize_product_text(product.get(field))
                for field in ("name", "description", "occasion")
            )

            if _contains_phrase(searchable_text, EXCLUDED_OCCASIONS):
                continue

            if weather_keywords and _contains_phrase(
                searchable_text,
                weather_keywords
            ):
                recommendations.append(product)

            # =====================================================
            # REMOVE DUPLICATES
            # =====================================================

        unique_products = {}

        for product in recommendations:
            unique_products[product["id"]] = product

        recommendations = list(
            unique_products.values()
        )

        # =====================================================
        # SORT BY RATING
        # =====================================================

        recommendations.sort(
            key=lambda x: float(
                x.get("rating") or 0
            ),
            reverse=True
        )

        # Maximum 8 products
        return recommendations[:8]

    except Exception as e:

        print(
            "Weather Recommendation Error:",
            str(e)
        )

        return []