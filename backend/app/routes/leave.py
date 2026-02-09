from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from uuid import UUID
from app.services.leave_service import LeaveService
from app.utils.permissions import role_required

leave_bp = Blueprint("leave", __name__, url_prefix="/leaves")


# ---------------- EMPLOYEE ----------------
@leave_bp.route("/apply", methods=["POST"])
@jwt_required()
@role_required("EMPLOYEE")
def apply_leave():
    data = request.get_json()

    data["start_date"] = datetime.strptime(
        data["start_date"], "%Y-%m-%d"
    ).date()

    data["end_date"] = datetime.strptime(
        data["end_date"], "%Y-%m-%d"
    ).date()

    try:
        leave, total_days = LeaveService.apply_leave(
            get_jwt_identity(), data
        )
    except ValueError as e:
        return {"message": str(e)}, 400

    return jsonify({
    "message": "Leave applied successfully",
    "leave_id": str(leave.id),
    "total_days": total_days,
    "status": leave.status
    }), 201

@leave_bp.route("/my", methods=["GET"])
@jwt_required()
@role_required("EMPLOYEE")
def my_leaves():
    identity = get_jwt_identity()
    user_id = identity if isinstance(identity, UUID) else UUID(identity)
    leaves = LeaveService.get_user_leaves(user_id)

    return jsonify([
        {
            "leave_id": str(l.id),
            "status": l.status,
            "start_date": l.start_date.isoformat(),
            "end_date": l.end_date.isoformat(),
            "total_days": l.total_days
        }
        for l in leaves
    ]), 200



# ---------------- HR ----------------

@leave_bp.route("/pending", methods=["GET"])
@jwt_required()
@role_required("HR")
def pending_leaves():
    leaves = LeaveService.get_pending_leaves()

    return jsonify([
        {
            "leave_id": str(l.id),
            "employee_id": str(l.user_id),
            "leave_type_id": str(l.leave_type_id),
            "start_date": l.start_date.isoformat(),
            "end_date": l.end_date.isoformat(),
            "total_days": l.total_days,
            "reason": l.reason
        }
        for l in leaves
    ])

@leave_bp.route("/<uuid:leave_id>/approve", methods=["POST"])
@jwt_required()
@role_required("HR")
def approve_leave(leave_id):
    try:
        leave = LeaveService.approve_leave(leave_id)
        print("TOTAL DAYS:", leave.total_days)
        return jsonify({
            "message": "Leave approved",
            "leave_id": str(leave.id),
            "status": leave.status
        }), 200
    
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@leave_bp.route("/<uuid:leave_id>/reject", methods=["POST"])
@jwt_required()
@role_required("HR")
def reject_leave(leave_id):
    leave = LeaveService.reject_leave(leave_id)

    return jsonify({
        "message": "Leave rejected",
        "leave_id": str(leave.id),
        "status": leave.status
    }), 200

