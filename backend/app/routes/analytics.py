from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from ..auth import require_token
from ..database import get_db
from ..models import Employee
router = APIRouter(prefix="/analytics", tags=["Analytics"], dependencies=[Depends(require_token)])
@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    return {"total_employees": db.query(Employee).count(), "active_employees": db.query(Employee).filter(Employee.employment_status=="Active").count(), "departments": db.query(func.count(func.distinct(Employee.department))).scalar(), "locations": db.query(func.count(func.distinct(Employee.location))).scalar()}
@router.get("/by-department")
def by_department(db: Session = Depends(get_db)):
    rows=db.query(Employee.department,func.count(Employee.id).label("employee_count")).group_by(Employee.department).order_by(Employee.department).all()
    return {"title":"Employee distribution by department","chart_type":"bar","category_field":"department","value_field":"employee_count","data":[{"department":n,"employee_count":c} for n,c in rows]}
@router.get("/by-location")
def by_location(db: Session = Depends(get_db)):
    rows=db.query(Employee.location,func.count(Employee.id).label("employee_count")).group_by(Employee.location).order_by(Employee.location).all()
    return {"title":"Employee distribution by location","chart_type":"bar","category_field":"location","value_field":"employee_count","data":[{"location":n,"employee_count":c} for n,c in rows]}
@router.get("/salary-by-department")
def salary_by_department(db: Session = Depends(get_db)):
    rows=db.query(Employee.department,func.round(func.avg(Employee.annual_salary),2).label("average_annual_salary")).group_by(Employee.department).order_by(Employee.department).all()
    return {"title":"Average annual salary by department","currency":"INR","data":[{"department":n,"average_annual_salary":float(v)} for n,v in rows]}
@router.get("/status")
def status_breakdown(db: Session = Depends(get_db)):
    rows=db.query(Employee.employment_status,func.count(Employee.id).label("employee_count")).group_by(Employee.employment_status).order_by(Employee.employment_status).all()
    return {"title":"Employees by employment status","data":[{"employment_status":n,"employee_count":c} for n,c in rows]}
