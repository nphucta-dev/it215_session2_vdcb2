"""
Phân tích và sửa lỗi FastAPIPhân tích và sửa lỗi FastAPI
Phần 1: Phân tích lỗi
1. Endpoint hiện tại trong source code là gì?
GET /student
2. Vì sao gọi GET /students lại bị 404 Not Found?
FastAPI matching URL chính xác tuyệt đối. Code đăng ký /student (không có s), nên khi client gọi /students — không có route nào khớp → FastAPI trả về 404 Not Found.
Client gọi: GET /students
FastAPI tìm route "/students" → ❌ không tồn tại
→ 404 Not Found
3. Vì sao /student chưa phù hợp với yêu cầu lấy danh sách?
Theo chuẩn RESTful:
URLÝ nghĩa/studentSingular → ngầm hiểu là 1 sinh viên cụ thể/studentsPlural → ngầm hiểu là danh sách sinh viên
Khách hàng yêu cầu lấy toàn bộ danh sách → phải dùng số nhiều /students.
4. Vì sao return students[0] chưa đúng?
students[0] chỉ lấy phần tử đầu tiên của list — tức là chỉ trả về {"id": 1, "name": "An"}. Yêu cầu nghiệp vụ là trả về toàn bộ danh sách → phải return students (cả list).
5. API đúng theo yêu cầu nên có đường dẫn là gì?
GET /students
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

@app.get("/students")
def get_all_students():
    return students 