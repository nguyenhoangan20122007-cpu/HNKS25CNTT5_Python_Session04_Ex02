sum = 0
count = 0 
for i in range(1, 8):
    revenue = int(input(f"Nhập doanh thu ngày {i}: "))
    if revenue >= 5000000:
        count +=1
    sum += revenue
    
print("--- BÁO CÁO DOANH THU ---")
print(f"Tổng doanh thu cả tuần: {sum}")
print(f"Doanh thu trung bình mỗi ngày: {sum/7} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>=5.000.000 VND): {count}")
