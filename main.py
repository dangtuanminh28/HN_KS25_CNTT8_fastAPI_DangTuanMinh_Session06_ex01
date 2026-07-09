from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CourseCreateRequest(BaseModel) :
    id: int
    code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    duration: int = Field(gt= 0)
    fee: int = Field(ge=0)

class CourseUpdateRequest(BaseModel) :
    code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    duration: int = Field(gt= 0)
    fee: int = Field(ge=0)

@app.get("/courses")
def get_all_course(keyword: Optional[str] = None, min_fee: Optional[int] = None, max_fee: Optional[int] = None) :
    if not courses :
        return{"message": "Danh sách rỗng!"}
    
    results = courses
    
    if keyword:
        key = keyword.lower()
        filtered_results = []
        for cour in results:
            if key in cour["name"].lower() or key in cour["code"].lower():
                filtered_results.append(cour)
        results = filtered_results

    if min_fee is not None:
        filtered_results = []
        for cour in results:
            if cour["fee"] >= min_fee:
                filtered_results.append(cour)
        results = filtered_results

    if max_fee is not None:
        filtered_results = []
        for cour in results:
            if cour["fee"] <= max_fee:
                filtered_results.append(cour)
        results = filtered_results

    return {"message": "Lấy danh sách khóa học thành công!", "data": results}


@app.get("/courses/{courses_id}")
def get_id_corses(courses_id: int) :
    for cour in courses :
        if cour["id"] == courses_id :
            return {"message": "Lấy id thành công!", "data": cour}
        
    return {"message": "Không tìm thấy id!"}

@app.post("/courses")
def add_courses(course_request: CourseCreateRequest):
    for cour in courses:
        if cour["code"].upper() == course_request.code.upper():
            return {"message": "Mã khóa học này đã tồn tại!"}

    new_course = course_request.model_dump()
    
    if len(courses) > 0:
        last_course = courses[-1]
        new_course["id"] = last_course["id"] + 1
    else:
        new_course["id"] = 1
        
    courses.append(new_course)
    return {"message": "Thêm danh sách thành công!", "data": new_course}

@app.put("/courses/{course_id}")
def update_course(course_id: int, course_request: CourseUpdateRequest):
    update_data = course_request.model_dump()

    found_course = None
    for cour in courses:
        if cour["id"] == course_id:
            found_course = cour

    if found_course is None:
        return {"message": "Không tìm thấy khóa học để cập nhật!"}

    for cour in courses:
        if cour["code"].upper() == update_data["code"].upper() and cour["id"] != course_id:
            return {"message": "Mã khóa học này đã tồn tại!"}

    found_course["code"] = update_data["code"]
    found_course["name"] = update_data["name"].strip()
    found_course["duration"] = update_data["duration"]
    found_course["fee"] = update_data["fee"]

    return {"message": "Cập nhật khóa học thành công!", "data": found_course}

@app.delete("/courses/{course_id}") 
def del_course(course_id: int) :
    for cour in courses :
        if cour['id'] == course_id :
            courses.remove(cour)
            return {"message": "Xóa khóa học thành công!"}
        
    return {"message": "Khóa học không tồn tại!"}