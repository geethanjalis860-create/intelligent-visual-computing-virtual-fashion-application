from flask import Blueprint, request, jsonify
from database import db
from models.recommendation import Recommendation

recommendation_bp = Blueprint("recommendation", __name__)


# Get Recommendations
@recommendation_bp.route("/recommendations/<int:user_id>", methods=["GET"])
def get_recommendations(user_id):

    recommendations = Recommendation.query.filter_by(user_id=user_id).all()

    result = []

    for item in recommendations:

        result.append({
            "id": item.id,
            "product_id": item.product_id,
            "score": item.score,
            "reason": item.reason
        })

    return jsonify(result)


# Save Recommendation
@recommendation_bp.route("/recommendations", methods=["POST"])
def save_recommendation():

    data = request.get_json()

    recommendation = Recommendation(
        user_id=data["user_id"],
        product_id=data["product_id"],
        score=data["score"],
        reason=data["reason"]
    )

    db.session.add(recommendation)
    db.session.commit()

    return jsonify({
        "message": "Recommendation Saved Successfully"
    })


# Delete Recommendation
@recommendation_bp.route("/recommendations/<int:id>", methods=["DELETE"])
def delete_recommendation(id):

    recommendation = Recommendation.query.get_or_404(id)

    db.session.delete(recommendation)
    db.session.commit()

    return jsonify({
        "message": "Recommendation Deleted"
    })