print("—— HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ——")

# Vòng lặp validation: chạy mãi cho đến khi nhập đúng
while True:
    new_employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if new_employee_count > 0:
        # Dữ liệu hợp lệ → thoát vòng lặp
        break

    # Dữ liệu không hợp lệ (0 hoặc âm) → báo lỗi và hỏi lại
    print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")

print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_employee_count} nhân sự mới!")
print("—— CHƯƠNG TRÌNH KẾT THÚC ——")