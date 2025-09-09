from flask import request, jsonify
from ..models import Question, Option, Category
from ..schemas import QuestionSchema
from ..extensions import db
from . import bp

question_schema = QuestionSchema()
questions_schema = QuestionSchema(many=True)


@bp.route("/questions", methods=["POST"])
def create_question():
    data = request.get_json() or {}

    # Required fields
    if not data.get("text") or not data.get("category_id"):
        return jsonify({"error": "text and category_id required"}), 400

    # Ensure category exists
    category = Category.query.get(data["category_id"])
    if not category:
        return jsonify({"error": "category not found"}), 404

    # Validate options
    options = data.get("options", [])
    if not isinstance(options, list) or len(options) < 2:
        return jsonify({"error": "at least 2 options required"}), 400
    if sum(1 for o in options if o.get("is_correct")) < 1:
        return jsonify({"error": "at least one correct option required"}), 400

    # Build question + options
    q = Question(text=data["text"], category=category)
    for opt in options:
        if "text" not in opt:
            return jsonify({"error": "each option must include text"}), 400
        q.options.append(Option(
            text=opt["text"],
            is_correct=bool(opt.get("is_correct", False))
        ))

    db.session.add(q)
    db.session.commit()
    return jsonify(question_schema.dump(q)), 201


@bp.route("/questions", methods=["GET"])
def list_questions():
    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 20))
    q = Question.query

    category_id = request.args.get("category_id")
    if category_id:
        q = q.filter_by(category_id=int(category_id))

    page_obj = q.paginate(page=page, per_page=per_page, error_out=False)
    return jsonify({
        "items": questions_schema.dump(page_obj.items),
        "total": page_obj.total,
        "page": page_obj.page,
        "per_page": page_obj.per_page
    }), 200


@bp.route("/questions/<int:q_id>", methods=["GET"])
def get_question(q_id):
    q = Question.query.get_or_404(q_id)
    return jsonify(question_schema.dump(q)), 200


@bp.route("/questions/<int:q_id>", methods=["PUT"])
def update_question(q_id):
    q = Question.query.get_or_404(q_id)
    data = request.get_json() or {}

    # Update text
    if "text" in data:
        q.text = data["text"]

    # Update category
    if "category_id" in data:
        category = Category.query.get(data["category_id"])
        if not category:
            return jsonify({"error": "category not found"}), 404
        q.category = category

    # Update options
    if "options" in data:
        options = data["options"]
        if not isinstance(options, list) or len(options) < 2:
            return jsonify({"error": "options must be a list with at least 2 items"}), 400
        if sum(1 for o in options if o.get("is_correct")) < 1:
            return jsonify({"error": "at least one correct option required"}), 400

        q.options.clear()
        for opt in options:
            if "text" not in opt:
                return jsonify({"error": "each option must include text"}), 400
            q.options.append(Option(
                text=opt["text"],
                is_correct=bool(opt.get("is_correct", False))
            ))

    db.session.commit()
    return jsonify(question_schema.dump(q)), 200


@bp.route("/questions/<int:q_id>", methods=["DELETE"])
def delete_question(q_id):
    q = Question.query.get_or_404(q_id)
    db.session.delete(q)
    db.session.commit()
    return "", 204
