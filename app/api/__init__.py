from flask import Blueprint

bp = Blueprint("api", __name__)

from . import categories, questions  # noqa: F401
