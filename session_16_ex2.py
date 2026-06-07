# (1) Lỗi 

# “Lỗi do gán list gây aliasing và không gán lại giá trị mới của string sau khi replace.”

# (2) SỬA CODE
# đơn thuốc hôm qua
yesterday_prescription = ["Panadol", "Vitamin C", "Amoxicillin"]


def update_prescription(old_prescription):
    new_prescription = []
    for item in old_prescription:
        new_prescription.append(item)

    # cập nhật thuốc
    for i, drug in enumerate(new_prescription):
        if drug == "Panadol":
            new_prescription[i] = "Paracetamol"

    # thêm thuốc mới
    new_prescription.append("Oresol")

    return new_prescription


# chạy
today_prescription = update_prescription(yesterday_prescription)

print("Đơn thuốc hôm qua:", yesterday_prescription)
print("Đơn thuốc hôm nay:", today_prescription)