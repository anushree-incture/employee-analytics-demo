from pydantic import BaseModel, ConfigDict
class EmployeeOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    employee_code: str
    full_name: str
    department: str
    location: str
    job_title: str
    annual_salary: float
    employment_status: str
