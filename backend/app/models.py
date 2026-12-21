from sqlalchemy import Column, Integer, String, Float
from .database import Base
class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    employee_code = Column(String(20), unique=True, index=True, nullable=False)
    full_name = Column(String(120), nullable=False)
    department = Column(String(80), nullable=False, index=True)
    location = Column(String(80), nullable=False, index=True)
    job_title = Column(String(100), nullable=False)
    annual_salary = Column(Float, nullable=False)
    employment_status = Column(String(20), nullable=False, default="Active")
