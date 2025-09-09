from flask import request, jsonify
from ..models import Category
from ..schemas import CategorySchema
from ..extensions import db
from . import bp

category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)


@bp.route("/categories", methods=["POST"])
def create_category():
    data = request.get_json() or {}
    if not data.get("name"):
        return jsonify({"error": "name is required"}), 400
    if Category.query.filter_by(name=data["name"]).first():
        return jsonify({"error": "category already exists"}), 400

    c = Category(name=data["name"])
    db.session.add(c)
    db.session.commit()
    return jsonify(category_schema.dump(c)), 201


@bp.route("/categories", methods=["GET"])
def list_categories():
    categories = Category.query.all()
    return jsonify(categories_schema.dump(categories)), 200


@bp.route("/categories/<int:cat_id>", methods=["GET"])
def get_category(cat_id):
    c = Category.query.get_or_404(cat_id)
    return jsonify(category_schema.dump(c)), 200


@bp.route("/categories/<int:cat_id>", methods=["PUT"])
def update_category(cat_id):
    c = Category.query.get_or_404(cat_id)
    data = request.get_json() or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "name is required"}), 400

    c.name = name
    db.session.commit()
    return jsonify(category_schema.dump(c)), 200


@bp.route("/categories/<int:cat_id>", methods=["DELETE"])
def delete_category(cat_id):
    c = Category.query.get_or_404(cat_id)
    db.session.delete(c)
    db.session.commit()
    return "", 204
