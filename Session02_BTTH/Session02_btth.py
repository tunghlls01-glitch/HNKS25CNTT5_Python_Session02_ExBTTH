from datetime import datetime 
name = input("Nhập tên bệnh nhân: ")
year = int(input("Nhập năm sinh: "))
day_sick = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhiệt độ cơ thể: "))
expense = float(input("Chi phí khám: "))
# check điều kiện
if name == "" :
    print("Tên không được để trống")
    exit()
elif year < 1900 or year > datetime.now().year :
    print("Năm sinh không hợp lệ")
    exit()
elif day_sick < 0:
    print("Số ngày bệnh phải >= 0")
    exit()
elif temperature < 30 or temperature > 45:
    print("Nhiệt độ nằm khoảng 30-45 độ C")
    exit()
elif expense <= 0:
    print("chi phí khám phải lớn hơn 0")
    exit()
# thông tin
year_old = datetime.now().year - year 
surcharge = (expense * 10)/100
total_expense = surcharge + expense
# trang thái
if temperature > 38 and day_sick > 3:
    status = "Nguy hiểm"
elif temperature > 38:
    status = "Sốt cao"
elif temperature > 37.5:
    status = "Sốt nhẹ"
else:
    status = "Bình thường"
# mức độ ưu tiên
if status == "Nguy hiểm":
    if year_old > 60:
        level = "Cấp cứu"
    else:
        level = "Ưu tiên cao"
else:
    level = "Bình thường"
# chi phí
cost_level = "Cao" if total_expense > 500000 else "Thấp"
# kết quả
print("--- Kết quả---")
print(f"Tên: {name}")
print(f"Tuổi: {year_old}")
print(f"Nhiệt độ: {temperature} độ C")
print(f"Số ngày bệnh: {day_sick}")

print(f"Tình trạng: {status}")
print(f"Mức độ ưu tiên: {level}")

print(f"Tổng chi phí: {total_expense} VNĐ")
print(f"Mức chi phí: {cost_level}")



