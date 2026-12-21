from sqlalchemy.orm import Session
from .models import Employee
ROWS = [
("EMP001","Aarav Sharma","Engineering","Bengaluru","Software Engineer",1450000,"Active"),
("EMP002","Diya Nair","Engineering","Mangaluru","Senior Developer",1850000,"Active"),
("EMP003","Rohan Iyer","Engineering","Hyderabad","QA Engineer",1120000,"Active"),
("EMP004","Meera Rao","Finance","Bengaluru","Finance Analyst",980000,"Active"),
("EMP005","Kabir Khan","Finance","Pune","Accountant",870000,"Active"),
("EMP006","Ananya Das","Human Resources","Mangaluru","HR Partner",1050000,"Active"),
("EMP007","Ishaan Patel","Sales","Mumbai","Sales Manager",1600000,"Active"),
("EMP008","Sara Thomas","Sales","Bengaluru","Account Executive",1250000,"Active"),
("EMP009","Vikram Shetty","Operations","Hyderabad","Operations Lead",1320000,"Active"),
("EMP010","Nisha Menon","Operations","Mangaluru","Operations Analyst",920000,"Active"),
("EMP011","Arjun Reddy","Engineering","Pune","DevOps Engineer",1720000,"Active"),
("EMP012","Tara Kapoor","Human Resources","Mumbai","Recruiter",880000,"Active"),
("EMP013","Neel Joshi","Sales","Pune","Sales Executive",960000,"Active"),
("EMP014","Pooja Kulkarni","Finance","Hyderabad","Finance Manager",1550000,"Active"),
("EMP015","Aditya Rao","Operations","Bengaluru","Business Analyst",1180000,"On Leave"),
("EMP016","Ira Fernandes","Engineering","Mumbai","Mobile Developer",1680000,"Active"),
("EMP017","Dev Malhotra","Sales","Hyderabad","Account Executive",1100000,"Active"),
("EMP018","Kavya Bhat","Human Resources","Pune","HR Analyst",940000,"Active"),
("EMP019","Rahul Verma","Finance","Mangaluru","Payroll Specialist",910000,"Active"),
("EMP020","Maya Krishnan","Operations","Mumbai","Supply Chain Analyst",1080000,"Active")]
def seed_database(db: Session):
    if db.query(Employee).count() == 0:
        for r in ROWS:
            db.add(Employee(employee_code=r[0], full_name=r[1], department=r[2], location=r[3], job_title=r[4], annual_salary=r[5], employment_status=r[6]))
        db.commit()
