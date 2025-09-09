from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from marshmallow import fields, validates_schema, ValidationError
from .models import Category, Question, Option
from .extensions import db

class OptionSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Option
        load_instance = True
        include_fk = True
        sqla_session = db.session

class QuestionSchema(SQLAlchemyAutoSchema):
    options = fields.Nested(OptionSchema, many=True, required=True)

    class Meta:
        model = Question
        load_instance = True
        include_relationships = True
        sqla_session = db.session

    @validates_schema
    def validate_options(self, data, **kwargs):
        options = data.get("options") or []
        if len(options) < 2:
            raise ValidationError("A question must have at least 2 options.", "options")
        correct_count = sum(1 for o in options if o.get("is_correct"))
        if correct_count < 1:
            raise ValidationError("At least one option must be marked is_correct=True.", "options")
        # If you need exactly one correct answer:
        # if correct_count != 1: raise ValidationError("Exactly one option must be correct.", "options")

class CategorySchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Category
        load_instance = True
        include_relationships = True
        sqla_session = db.session
