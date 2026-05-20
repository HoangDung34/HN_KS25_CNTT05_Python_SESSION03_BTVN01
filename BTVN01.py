'''
1. Phân tích lỗi
    1.1. Dò luồng thực thi của chương trình (trace code)
        nhập lần lượt:
            Nhân viên 1: 5.000.000
            Nhân viên 2: 4.000.000
            Nhân viên 3: 6.000.000
        Lần 1:
            gán biến total_budget = 0
            sau khi nhập lương sẽ bắt đầu cộng dồn: total_budget += salary
        lần 2:
            gán lại biến total_budget = 0
            sau khi nhập lương sẽ bắt đầu cộng dồn: total_budget += salary
        lần 3:
            gán lại biến total_budget = 0
            sau khi nhập lương sẽ bắt đầu cộng dồn: total_budget += salary

    1.2.Giải thích rõ tại sao biến total_budget không cộng dồn được?
        Do mỗi lần lặp biến total_budget = 0 lại bị ghi đè một giá trị mới nên giá trị cũ bị mất chỉ hiện giá trị mới
    
    1.3. Lỗi logic:
        Do total_budget = 0 đặt trong vòng lặp nên mỗi lần lặp total_budget lại reset lại gán total_budget = 0 nên tổng tiền không cộng dồn được
'''
# 2. Sửa lỗi

print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Khởi tạo chiếc hộp dựng tổng tiền
total_budget = 0

# Vòng Lặp chạy 3 Lần dể nhập Lương cho 3 nhân viên
for employee_number in range(1, 4):

    print ("Đang xử lý nhân viên số", employee_number)
    # Nhập mức Lương
    salary = int(input(" Nhập mức Lương (VNĐ): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print (" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")