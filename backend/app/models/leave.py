import uuid
from app.extensions import db

class LeaveType(db.Model):
    __tablename__ = "leave_types"

    id = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), nullable=False)
    is_active = db.Column(db.Boolean, default=True)


# class LeaveRequest(db.Model):
#     __tablename__ = "leave_requests"

#     id = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
#     user_id = db.Column(db.UUID(as_uuid=True), db.ForeignKey("users.id"), nullable=False)
#     leave_type_id = db.Column(db.UUID(as_uuid=True), db.ForeignKey("leave_types.id"))
#     start_date = db.Column(db.Date, nullable=False)
#     end_date = db.Column(db.Date, nullable=False)
#     status = db.Column(db.String(30), nullable=False)
#     reason = db.Column(db.Text)
#     created_at = db.Column(db.DateTime, server_default=db.func.now())

class LeaveLedger(db.Model):
    __tablename__ = "leave_ledger"

    id = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = db.Column(db.UUID(as_uuid=True), db.ForeignKey("users.id"), nullable=False)
    leave_type_id = db.Column(db.UUID(as_uuid=True), db.ForeignKey("leave_types.id"), nullable=False)

    year = db.Column(db.Integer, nullable=False)

    total_quota = db.Column(db.Integer, nullable=False)
    used_days = db.Column(db.Integer, default=0)
    remaining_days = db.Column(db.Integer, nullable=False)

    __table_args__ = (
        db.UniqueConstraint("user_id", "leave_type_id", "year"),
    )

