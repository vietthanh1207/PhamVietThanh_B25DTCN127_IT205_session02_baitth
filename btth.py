from datetime import datetime

name = input("Hãy nhập họ tên: ")
date = int(input("Nhập năm sinh của bạn: "))
day = int(input("Số ngày bị bệnh: "))
c = float(input("Nhiệt độ cơ thể: "))
tien = float(input("Chi phí khám: "))

if name == "":
    print("Tên bạn không được để trống")

elif date < 1900 or date > datetime.now().year:
    print("Năm sinh không hợp lệ")

elif day < 0:
    print("Số ngày bệnh phải lớn hơn hoặc bằng 0")

elif c < 30 or c > 45:
    print("Nhiệt độ không hợp lệ")

elif tien <= 0:
    print("Chi phí khám phải lớn hơn 0")

else:
    age = datetime.now().year - date

    phu_phi = tien * 0.1
    tong = tien + phu_phi

    if c > 38 and day > 3:
        tinh_trang = "Nguy hiểm"
    elif c > 38:
        tinh_trang = "Sốt cao"
    elif c > 37.5:
        tinh_trang = "Sốt nhẹ"
    else:
        tinh_trang = "Bình thường"

    if tinh_trang == "Nguy hiểm":
        if age > 60:
            uu_tien = "Cấp cứu"
        else:
            uu_tien = "Ưu tiên cao"
    else:
        uu_tien = "Bình thường"

    muc_chi_phi = "Cao" if tong > 500000 else "Thấp"

    print("\n===== THÔNG TIN BỆNH NHÂN =====")
    print("Tên:", name)
    print("Tuổi:", age)
    print("Số ngày bị bệnh:", day)
    print("Nhiệt độ:", c, "°C")

    print("\n===== CHI PHÍ =====")
    print("Chi phí khám:", tien)
    print("Phụ phí:", phu_phi)
    print("Tổng chi phí:", tong)
    print("Mức chi phí:", muc_chi_phi)

    print("\n===== ĐÁNH GIÁ =====")
    print("Tình trạng:", tinh_trang)
    print("Mức độ ưu tiên:", uu_tien)