# branch_count = int( input("Nhập sổ lượng chi nhánh: "))
# month_count = 3

# for month in range(1, month_count + 1):
#     for branch in range(1, branch_count + 1):
#         revenue = int(
#             input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
#         )

#         print(
#             f"Chi nhánh {branch}, tháng {month}: "
#             f"{revenue} triệu đồng"
#         )
#  lỗi ở đây là dùng vòng lặp lồng bị nhầm nên gom nhóm sai 
# vòng lặp ngoài nên duyệt theo chi nhánh 
#  vòng lặp trong thì lặp theo tháng 


branch_count = int( input("Nhập sổ lượng chi nhánh: "))
month_count = 3

for  branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        print(
            f"Chi nhánh {branch}, tháng {month}: "
            f"{revenue} triệu đồng"
        )