from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from ..auth import require_token
from ..database import get_db
from ..models import Employee
from ..schemas import EmployeeOut
router = APIRouter(prefix="/employees", tags=["Employees"], dependencies=[Depends(require_token)])
@router.get("", response_model=list[EmployeeOut])
def list_employees(department: str | None = Query(None), location: str | None = Query(None), status: str | None = Query(None, alias="employment_status"), db: Session = Depends(get_db)):
    q = db.query(Employee)
    if department: q = q.filter(Employee.department.ilike(f"%{department}%"))
    if location: q = q.filter(Employee.location.ilike(f"%{location}%"))
    if status: q = q.filter(Employee.employment_status.ilike(status))
    return q.order_by(Employee.employee_code).all()
@router.get("/{employee_code}", response_model=EmployeeOut)
def get_employee(employee_code: str, db: Session = Depends(get_db)):
    employee = db.query(Employee).filter(Employee.employee_code == employee_code).first()
    if not employee: raise HTTPException(status_code=404, detail="Employee not found")
    return employee
