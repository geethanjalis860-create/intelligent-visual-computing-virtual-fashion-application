import os

import requests
from flask import Blueprint, Response, jsonify, request

stability_bp = Blueprint("stability_3d", __name__)

STABILITY_3D_URL = "https://api.stability.ai/v2beta/3d/stable-fast-3d"
MAX_IMAGE_BYTES = 10 * 1024 * 1024  # Stability limit for input images
ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}


@stability_bp.route("/3d/generate", methods=["POST"])
def generate_3d_model():
    api_key = os.getenv("STABILITY_API_KEY", "").strip()
    if not api_key:
        return jsonify({"status": "error", "message": "STABILITY_API_KEY is missing in backend/.env"}), 500

    image = request.files.get("image")
    if image is None or not image.filename:
        return jsonify({"status": "error", "message": "No image uploaded."}), 400
    if image.mimetype not in ALLOWED_TYPES:
        return jsonify({"status": "error", "message": "Use a JPG, PNG or WebP image."}), 400

    image_bytes = image.read()
    if len(image_bytes) > MAX_IMAGE_BYTES:
        return jsonify({"status": "error", "message": "Image must be smaller than 10 MB."}), 400

    ext = {"image/jpeg": "jpg", "image/png": "png", "image/webp": "webp"}[image.mimetype]

    try:
        upstream = requests.post(
            STABILITY_3D_URL,
            headers={"Authorization": f"Bearer {api_key}"},
            files={"image": (f"image.{ext}", image_bytes, image.mimetype)},
            timeout=180,
        )
    except requests.Timeout:
        return jsonify({"status": "error", "message": "Stability API timed out. Try again."}), 504
    except requests.RequestException as exc:
        return jsonify({"status": "error", "message": f"Could not reach Stability API: {exc}"}), 502

    if upstream.status_code != 200:
        try:
            payload = upstream.json()
            detail = payload.get("errors") or payload.get("message") or payload.get("name") or upstream.text
        except ValueError:
            detail = upstream.text
        return jsonify({
            "status": "error",
            "message": f"Stability API error {upstream.status_code}: {detail}",
        }), upstream.status_code

    # Binary GLB straight through to the browser.
    return Response(upstream.content, mimetype="model/gltf-binary")