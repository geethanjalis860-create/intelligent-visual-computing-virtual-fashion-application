from database.db import mysql


def recommend(
    product_id=None,
    gender="",
    occasion="",
    color="",
    size=""
):

    cursor = mysql.connection.cursor()

    # ==========================================
    # Get products
    # ==========================================

    cursor.execute(
        """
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
        """
    )

    products = cursor.fetchall()

    cursor.close()

    # ==========================================
    # Clean user inputs
    # ==========================================

    gender = str(gender or "").strip().lower()
    occasion = str(occasion or "").strip().lower()
    color = str(color or "").strip().lower()
    size = str(size or "").strip().lower()

    recommendations = []

    # ==========================================
    # STRICT MATCHING
    # ONLY:
    # Gender
    # Occasion
    # Color
    # Size
    # ==========================================

    for product in products:

        product_gender = str(
            product.get("gender") or ""
        ).strip().lower()

        product_occasion = str(
            product.get("occasion") or ""
        ).strip().lower()

        product_color = str(
            product.get("color") or ""
        ).strip().lower()

        product_size = str(
            product.get("size") or ""
        ).strip().lower()

        # ======================================
        # Gender
        # ======================================

        if gender and product_gender != gender:
            continue

        # ======================================
        # Occasion
        # ======================================

        if occasion and product_occasion != occasion:
            continue

        # ======================================
        # Color
        # ======================================

        if color and product_color != color:
            continue

        # ======================================
        # Size
        # ======================================

        if size and product_size != size:
            continue

        # ======================================
        # Product matches
        # ======================================

        recommendations.append(product)

    # ==========================================
    # Return recommendations
    # ==========================================

    return recommendations[:6]