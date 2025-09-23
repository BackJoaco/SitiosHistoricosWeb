from flask import render_template
from flask import Blueprint
from src.core import board

bp = Blueprint("users", __name__, url_prefix="/usuarios")

@bp.get("/")
def index():
    users = board.list_users()
    return render_template("issues/index.html", users=users)