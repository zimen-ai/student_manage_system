from fastapi import FastAPI
import uvicorn
from fastapi.staticfiles import StaticFiles
from student_app.to_api_controller.stu_to_api import app_stu
from student_app.to_api_controller.course_to_api import app_course
from student_app.to_api_controller.job_to_api import app_job
from student_app.service.statistics_to_api import app_service

app = FastAPI(
    title="沃林学生管理系统",
    description="学生信息管+成绩管理+就业管理",
    version="1.0.0"
)

app.include_router(app_stu, prefix="/students", tags=["student management"])
app.include_router(app_course, prefix="/course", tags=["course management"])
app.include_router(app_job, prefix="/employment", tags=["employment management"])
app.include_router(app_service, prefix="/service", tags=["service management"])
app.mount("/api", StaticFiles(directory="./web/api", html=True), name="index")

if __name__ == "__main__":
    uvicorn.run("main:app", host="192.168.63.32", port=80, reload=True)
