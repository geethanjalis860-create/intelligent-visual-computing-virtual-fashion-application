import os

from flask import Flask, send_from_directory, jsonify
from flask_cors import CORS
import config
from database.db import mysql


# ============================================================
# CREATE FLASK APP
# ============================================================

app = Flask(__name__)


# ============================================================
# BASE DIRECTORY
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# ============================================================
# CORS
# ============================================================

CORS(
    app,
    resources={
        r"/api/*": {"origins": "*"},
        r"/static/*": {"origins": "*"},
        r"/ai/*": {"origins": "*"}
    }
)


# ============================================================
# MYSQL CONFIGURATION
# ============================================================

app.config["MYSQL_HOST"] = "127.0.0.1"
app.config["MYSQL_PORT"] = 8889
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "root"
app.config["MYSQL_DB"] = "major_project"

app.config["MYSQL_CURSORCLASS"] = "DictCursor"

mysql.init_app(app)

# ============================================================
# PRODUCT UPLOAD FOLDER
# ============================================================

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "static",
    "uploads"
)

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ============================================================
# PRODUCT IMAGE SERVING
# ============================================================

@app.route(
    "/static/uploads/<path:filename>",
    methods=["GET"]
)
def uploaded_file(filename):

    filename = os.path.basename(filename)

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    print("\n========================================")
    print("PRODUCT IMAGE REQUEST")
    print("Filename :", filename)
    print("Full path:", file_path)
    print("Exists   :", os.path.isfile(file_path))
    print("========================================\n")

    if not os.path.isfile(file_path):

        return jsonify({
            "status": "error",
            "message": "Product image not found",
            "filename": filename,
            "path": file_path
        }), 404

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


# ============================================================
# WARDROBE AI UPLOAD FOLDER
# ============================================================

WARDROBE_UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "ai",
    "wardrobe_ai",
    "uploads"
)

os.makedirs(
    WARDROBE_UPLOAD_FOLDER,
    exist_ok=True
)


# ============================================================
# WARDROBE AI IMAGE SERVING
# ============================================================

@app.route(
    "/ai/wardrobe_ai/uploads/<path:filename>",
    methods=["GET"]
)
def wardrobe_image(filename):

    filename = os.path.basename(filename)

    file_path = os.path.join(
        WARDROBE_UPLOAD_FOLDER,
        filename
    )

    print("\n========================================")
    print("WARDROBE IMAGE REQUEST")
    print("Filename :", filename)
    print("Full path:", file_path)
    print("Exists   :", os.path.isfile(file_path))
    print("========================================\n")

    if not os.path.isfile(file_path):

        return jsonify({
            "status": "error",
            "message": "Wardrobe image not found",
            "filename": filename,
            "path": file_path
        }), 404

    return send_from_directory(
        WARDROBE_UPLOAD_FOLDER,
        filename
    )


# ============================================================
# VIRTUAL TRY-ON UPLOAD FOLDER
# ============================================================

TRYON_UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "ai",
    "virtual_tryon",
    "uploads"
)

os.makedirs(
    TRYON_UPLOAD_FOLDER,
    exist_ok=True
)


# ============================================================
# VIRTUAL TRY-ON OUTPUT FOLDER
# ============================================================

TRYON_OUTPUT_FOLDER = os.path.join(
    BASE_DIR,
    "ai",
    "virtual_tryon",
    "outputs"
)

os.makedirs(
    TRYON_OUTPUT_FOLDER,
    exist_ok=True
)


# Save folders in Flask configuration

app.config["TRYON_UPLOAD_FOLDER"] = TRYON_UPLOAD_FOLDER
app.config["TRYON_OUTPUT_FOLDER"] = TRYON_OUTPUT_FOLDER


# ============================================================
# VIRTUAL TRY-ON UPLOAD IMAGE SERVING
# ============================================================

@app.route(
    "/ai/virtual_tryon/uploads/<path:filename>",
    methods=["GET"]
)
def tryon_upload_image(filename):

    filename = os.path.basename(filename)

    file_path = os.path.join(
        TRYON_UPLOAD_FOLDER,
        filename
    )

    print("\n========================================")
    print("TRY-ON UPLOAD IMAGE REQUEST")
    print("Filename :", filename)
    print("Full path:", file_path)
    print("Exists   :", os.path.isfile(file_path))
    print("========================================\n")

    if not os.path.isfile(file_path):

        return jsonify({
            "status": "error",
            "message": "Try-on upload image not found",
            "filename": filename,
            "path": file_path
        }), 404

    return send_from_directory(
        TRYON_UPLOAD_FOLDER,
        filename
    )


# ============================================================
# VIRTUAL TRY-ON RESULT IMAGE SERVING
# ============================================================

@app.route(
    "/ai/virtual_tryon/outputs/<path:filename>",
    methods=["GET"]
)
def tryon_output_image(filename):

    filename = os.path.basename(filename)

    file_path = os.path.join(
        TRYON_OUTPUT_FOLDER,
        filename
    )

    print("\n========================================")
    print("TRY-ON OUTPUT IMAGE REQUEST")
    print("Filename :", filename)
    print("Full path:", file_path)
    print("Exists   :", os.path.isfile(file_path))
    print("========================================\n")

    if not os.path.isfile(file_path):

        return jsonify({
            "status": "error",
            "message": "Try-on output image not found",
            "filename": filename,
            "path": file_path
        }), 404

    return send_from_directory(
        TRYON_OUTPUT_FOLDER,
        filename
    )


# ============================================================
# RESULT FOLDER
# ============================================================

RESULT_FOLDER = os.path.join(
    BASE_DIR,
    "static",
    "results"
)

os.makedirs(
    RESULT_FOLDER,
    exist_ok=True
)

app.config["RESULT_FOLDER"] = RESULT_FOLDER


# ============================================================
# RESULT IMAGE SERVING
# ============================================================

@app.route(
    "/static/results/<path:filename>",
    methods=["GET"]
)
def result_file(filename):

    filename = os.path.basename(filename)

    file_path = os.path.join(
        RESULT_FOLDER,
        filename
    )

    print("\n========================================")
    print("RESULT IMAGE REQUEST")
    print("Filename :", filename)
    print("Full path:", file_path)
    print("Exists   :", os.path.isfile(file_path))
    print("========================================\n")

    if not os.path.isfile(file_path):

        return jsonify({
            "status": "error",
            "message": "Result image not found",
            "filename": filename,
            "path": file_path
        }), 404

    return send_from_directory(
        RESULT_FOLDER,
        filename
    )


# ============================================================
# IMPORT ROUTES
# ============================================================

# ---------------- Authentication ----------------

from routes.auth_routes import auth
from routes.user_routes import user_bp
from routes.admin_routes import admin_bp


# ---------------- Product Modules ----------------

from routes.product_routes import product_bp
from routes.category_routes import category_bp
from routes.cart_routes import cart_bp
from routes.order_routes import order_bp
from routes.payment_routes import payment_bp
from routes.review_routes import review_bp
from routes.wishlist_routes import wishlist_bp


# ---------------- User Features ----------------

from routes.wardrobe_routes import wardrobe_bp


# ---------------- AI Modules ----------------

from routes.recommendation_routes import recommendation_bp
from routes.size_routes import size_bp
from routes.skintone_routes import skintone_bp
from routes.weather_routes import weather_bp
from routes.occasion_routes import occasion_bp
from routes.outfit_routes import outfit_bp
from routes.chat_routes import chat_bp


# ---------------- Advanced AI Features ----------------

from routes.tryon_routes import tryon_bp
from routes.hologram_routes import hologram_bp
from routes.stability_routes import stability_bp


# ============================================================
# REGISTER BLUEPRINTS
# ============================================================

# ---------------- Authentication ----------------

app.register_blueprint(
    auth,
    url_prefix="/api"
)


# ---------------- Users ----------------

app.register_blueprint(
    user_bp,
    url_prefix="/api"
)


# ---------------- Admin ----------------

app.register_blueprint(
    admin_bp,
    url_prefix="/api"
)


# ---------------- Products ----------------

app.register_blueprint(
    product_bp,
    url_prefix="/api"
)


# ---------------- Categories ----------------

app.register_blueprint(
    category_bp,
    url_prefix="/api"
)


# ---------------- Cart ----------------

app.register_blueprint(
    cart_bp,
    url_prefix="/api"
)


# ---------------- Wishlist ----------------

app.register_blueprint(
    wishlist_bp,
    url_prefix="/api"
)


# ---------------- Orders ----------------

app.register_blueprint(
    order_bp,
    url_prefix="/api"
)


# ---------------- Payments ----------------

app.register_blueprint(
    payment_bp,
    url_prefix="/api"
)


# ---------------- Reviews ----------------

app.register_blueprint(
    review_bp,
    url_prefix="/api"
)


# ============================================================
# AI FASHION MODULES
# ============================================================

# ---------------- AI Recommendation ----------------

app.register_blueprint(
    recommendation_bp,
    url_prefix="/api"
)


# ---------------- Size Prediction ----------------

app.register_blueprint(
    size_bp,
    url_prefix="/api"
)


# ---------------- Skin Tone Detection ----------------

app.register_blueprint(
    skintone_bp,
    url_prefix="/api"
)


# ---------------- Outfit Matching ----------------

app.register_blueprint(
    outfit_bp,
    url_prefix="/api"
)


# ---------------- Wardrobe AI ----------------

app.register_blueprint(
    wardrobe_bp,
    url_prefix="/api"
)


# ---------------- Weather AI ----------------

app.register_blueprint(
    weather_bp,
    url_prefix="/api"
)


# ---------------- Occasion AI ----------------

app.register_blueprint(
    occasion_bp,
    url_prefix="/api"
)


# ---------------- AI Fashion Chat ----------------

app.register_blueprint(
    chat_bp,
    url_prefix="/api"
)


# ============================================================
# ADVANCED AI FEATURES
# ============================================================

# ---------------- Virtual Try-On ----------------

app.register_blueprint(
    tryon_bp,
    url_prefix="/api"
)


# ---------------- Hologram ----------------

app.register_blueprint(
    hologram_bp,
    url_prefix="/api"
)

# ---------------- Stability 3D Generation ----------------

app.register_blueprint(
    stability_bp,
    url_prefix="/api"
)

# ============================================================
# DATABASE UPGRADE (idempotent: adds checkout/payment/review columns)
# ============================================================

from database.ensure_schema import ensure_schema
ensure_schema(app)


# ============================================================
# HOME API
# ============================================================

@app.route(
    "/",
    methods=["GET"]
)
def home():

    return jsonify({

        "status": "success",

        "message":
            "AI Fashion Platform Backend Running Successfully",

        "server":
            "Flask",

        "database":
            app.config["MYSQL_DB"],

        "modules": [

            "Authentication",
            "Users",
            "Admin",
            "Products",
            "Categories",
            "Cart",
            "Wishlist",
            "Orders",
            "Payments",
            "AI Recommendation",
            "Size Prediction",
            "Skin Tone Detection",
            "Outfit Matching",
            "Wardrobe AI",
            "Weather AI",
            "Occasion AI",
            "AI Fashion Chat",
            "Virtual Try On",
            "Hologram",
            "Stability 3D Product Studio"

        ],

        "folders": {

            "product_uploads":
                UPLOAD_FOLDER,

            "wardrobe_uploads":
                WARDROBE_UPLOAD_FOLDER,

            "tryon_uploads":
                TRYON_UPLOAD_FOLDER,

            "tryon_outputs":
                TRYON_OUTPUT_FOLDER,

            "results":
                RESULT_FOLDER

        }

    })


# ============================================================
# HEALTH CHECK
# ============================================================

@app.route(
    "/health",
    methods=["GET"]
)
def health():

    mysql_status = False

    try:

        with app.app_context():

            cursor = mysql.connection.cursor()

            cursor.execute("SELECT 1")

            cursor.fetchone()

            cursor.close()

            mysql_status = True

    except Exception as e:

        print("MYSQL HEALTH CHECK ERROR:", str(e))

        mysql_status = False


    return jsonify({

        "status": "success",

        "message":
            "Flask server is running",

        "mysql_database":
            app.config["MYSQL_DB"],

        "mysql_connected":
            mysql_status,

        "product_upload_folder_exists":
            os.path.exists(UPLOAD_FOLDER),

        "wardrobe_uploads_folder_exists":
            os.path.exists(WARDROBE_UPLOAD_FOLDER),

        "tryon_upload_folder_exists":
            os.path.exists(TRYON_UPLOAD_FOLDER),

        "tryon_output_folder_exists":
            os.path.exists(TRYON_OUTPUT_FOLDER),

        "result_folder_exists":
            os.path.exists(RESULT_FOLDER)

    })


# ============================================================
# ERROR HANDLING
# ============================================================

@app.errorhandler(404)
def not_found(error):

    return jsonify({

        "status": "error",

        "message":
            "Route Not Found",

        "path":
            request_path(error)

    }), 404


def request_path(error):

    try:
        from flask import request
        return request.path
    except Exception:
        return "Unknown"


@app.errorhandler(500)
def internal_error(error):

    return jsonify({

        "status": "error",

        "message":
            "Internal Server Error"

    }), 500


# ============================================================
# RUN SERVER
# ============================================================

if __name__ == "__main__":

    print()
    print("================================================")
    print("       AI FASHION PLATFORM BACKEND")
    print("================================================")
    print("Server    : http://127.0.0.1:5000")
    print("Health    : http://127.0.0.1:5000/health")
    print("Products  : http://127.0.0.1:5000/api/products")
    print("Chat      : http://127.0.0.1:5000/api/chat")
    print("Database  : major_project")
    print("MySQL     : 127.0.0.1:8889")
    print("================================================")
    print("Product uploads :", UPLOAD_FOLDER)
    print("Wardrobe uploads:", WARDROBE_UPLOAD_FOLDER)
    print("Try-on uploads  :", TRYON_UPLOAD_FOLDER)
    print("Try-on outputs  :", TRYON_OUTPUT_FOLDER)
    print("Results         :", RESULT_FOLDER)
    print("================================================")
    print()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )