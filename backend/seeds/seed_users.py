from app import create_app, db
from app.models.user import User
from app.models.role import Role

app = create_app()

with app.app_context():
    hr_role = Role.query.filter_by(name="HR").first()
    emp_role = Role.query.filter_by(name="EMPLOYEE").first()

    hr = User(email="hr@nexus.com", full_name="HR Manager")
    hr.set_password("hr123")  

    emp1 = User(email="emp1@nexus.com", full_name="Employee One")
    emp1.set_password("emp123") 

    emp2 = User(email="emp2@nexus.com", full_name="Employee Two")
    emp2.set_password("emp123")  

    hr.roles.append(hr_role)
    emp1.roles.append(emp_role)
    emp2.roles.append(emp_role)

    db.session.add_all([hr, emp1, emp2])
    db.session.commit()

    print("✅ Users and roles seeded")
