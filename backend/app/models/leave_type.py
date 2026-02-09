# app/models/leave_type.py
import uuid
from app.extensions import db

class LeaveType(db.Model):
    __tablename__ = "leave_types"

    id = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(50), unique=True, nullable=False)
    yearly_quota = db.Column(db.Integer, nullable=False)
