so_luong = int(input("nhập số lượng nhân viên"))
for i in range(1 , so_luong+1) :
    print(f"nhập thông tin nhân viên thứ {i}")
    name = input("nhập họ tên nhân viên")
    date = int(input("nhập só ngày làm việc"))
    if date < 0 or date > 22 : 
        print("Dữ liệu không hợp lệ")
        continue
    if date == 0 :
        print("nhân viên nghỉ toàn bộ tháng")
    for i in range(date) :
        print("*" , end = " ")
    if date >= 18 :
        print("làm việc chăm chỉ")
    elif date < 10 :
        print("làm việc ít")
    else :
        print("làm việc bình thường")
