branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")

    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    match choice:
        case 1:
            print("\nBÁO CÁO DOANH THU TỔNG HỢP")
            print("-" * 75)
            print(f"{'Tên chi nhánh':<30}{'Doanh thu':>20}{'Trạng thái':>18}")
            print("-" * 75)

            for index in range(len(branch_names)):
                if target_achieved[index] == True:
                    status = "Đạt"
                else:
                    status = "Không Đạt"

                revenue_text = f"{daily_revenues[index]:,}".replace(",", "") + " VNĐ"
                print(f"{branch_names[index]:<30}" f"{revenue_text:>20}" f"{status:>18}")

            total_revenue = sum(daily_revenues)
            total_revenue_text = f"{total_revenue}".replace(",", "") + " VNĐ"
            print("-" * 78)
            print(f"==> Tổng doanh thu toàn vùng: {total_revenue_text}")

        case 2:
            highest = max(daily_revenues)
            lowest = min(daily_revenues)

            index_highest = daily_revenues.index(highest)
            index_lowest = daily_revenues.index(lowest)

            highest_result = f"{highest}".replace(",", ".") + " VNĐ"
            lowest_result = f"{lowest}".replace(",", ".") + " VNĐ"

            print("\nTHỐNG KÊ CHI NHÁNH CAO NHẤT / THẤP NHẤT")
            print(f"Chi nhánh doanh thu cao nhất: {branch_names[index_highest]}" f"- {highest_result}")
            print(f"Chi nhánh doanh thu thấp nhất: {branch_names[index_lowest]}" f"- {lowest_result}")

        case 3:
            failed_branches = []

            for index in range(len(target_achieved)):
                if target_achieved[index] == False:
                    failed_branches.append(branch_names[index])

            print("\nDANH SÁCH CƠ SỞ KHÔNG ĐẠT CHỈ TIÊU")
            print(failed_branches)

        case 4 :
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ")