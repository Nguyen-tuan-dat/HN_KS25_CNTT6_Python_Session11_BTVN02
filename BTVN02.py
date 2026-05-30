
# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# 1. INPUT / OUTPUT:
#    - Input: Dictionary 'employee' chứa thông tin nhân sự ban đầu.
#    - Output: Mã, họ tên hiển thị tường minh và dictionary sau khi cập nhật/xóa key.

# 2. ĐỀ XUẤT GIẢI PHÁP:
#    - Thay thế việc dùng chỉ mục (index) và sai key bằng các key chính xác:
#      + Lấy mã bằng "employee_id", lấy tên bằng "full_name".
#      + Cập nhật trạng thái bằng key "status".
#    - Sửa lỗi cú pháp thêm/xóa:
#      + Dùng cú pháp gán trực tiếp dict[new_key] = value để thêm "base_salary".
#      + Dùng từ khóa del kết hợp đúng key "department" để xóa phòng ban.

# 3. THIẾT KẾ THUẬT TOÁN (MÔ TẢ LUỒNG):
#    - Bước 1: Khởi tạo dữ liệu gốc cho dictionary 'employee'.
#    - Bước 2: Truy xuất và gán dữ liệu cho hai biến 'employee_id' và 'full_name'.
#    - Bước 3: Gán đè giá trị mới cho key 'status' để đổi trạng thái.
#    - Bước 4: Tạo cặp key-value mới cho 'base_salary'.
#    - Bước 5: Sử dụng từ khóa del để giải phóng key 'department'.
#    - Bước 6: In kết quả đầu ra màn hình console theo định dạng yêu cầu.


employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# 1. Lấy mã nhân viên chính xác qua key "employee_id"
employee_id = employee["employee_id"]

# 2. Lấy họ tên nhân viên chính xác qua key "full_name"
full_name = employee["full_name"]

# 3. Cập nhật đúng key trạng thái nhân viên từ "probation" thành "official"
employee["status"] = "official"

# 4. Thêm thông tin lương cơ bản bằng cú pháp gán key mới cho dictionary
employee["base_salary"] = 15000000

# 5. Xóa thông tin phòng ban bằng cách chỉ định đúng key "department"
del employee["department"]

# Hiển thị kết quả chuẩn hóa đầu ra theo yêu cầu nghiệp vụ
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)