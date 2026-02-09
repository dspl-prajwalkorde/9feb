from flask import Blueprint
from app.utils.permissions import role_required

hr_bp = Blueprint("hr", __name__, url_prefix="/hr")

@hr_bp.route("/dashboard")
@role_required("HR")
def dashboard():
    return {"message": "Welcome HR"}
