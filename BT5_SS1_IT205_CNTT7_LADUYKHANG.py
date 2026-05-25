# BẮT ĐẦU CHƯƠNG TRÌNH

# Hiển thị màn hình chào mừng

# Nhập họ tên bệnh nhân
# Lưu vào patient_name

# Nhập mã bệnh nhân
# Lưu vào patient_id

# Nhập tuổi
# Ép kiểu sang int
# Lưu vào patient_age

# Nhập nhiệt độ cơ thể
# Ép kiểu sang float
# Lưu vào body_temperature

# Nhập nhịp tim
# Ép kiểu sang int
# Lưu vào heart_rate

# Nhập cân nặng
# Ép kiểu sang float
# Lưu vào body_weight

# Nhập khoa khám bệnh
# Lưu vào examination_department

# Hiển thị Phiếu Khám Bệnh Điện Tử

# Hiển thị Log hệ thống:
# - Kiểu dữ liệu của tuổi
# - Kiểu dữ liệu của nhiệt độ
# - Kiểu dữ liệu của nhịp tim
# - Kiểu dữ liệu của cân nặng

# KẾT THÚC CHƯƠNG TRÌNH

name_patient = input ('Vui lòng nhập họ và tên: ')
id_patient = input ('Vui lòng nhập mã bệnh nhân (Yêu cầu: BN + năm sinh + 3 số cuối điện thoại): ')
age = int(input('Vui lòng nhập tuổi: '))
temperature = float(input('Vui lòng nhập nhiệt độ cơ thể (độ C): '))
heart_rate = int(input('Vui lòng nhập chỉ số nhịp tim (BPM): '))
weight = float(input('Vui lòng nhập cân nặng (kg): '))
department = input('Vui lòng chọn khoa khám: ')

print ('===============================')
print ('--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---')
print ('===============================')

print ('Mã bệnh nhân       :', id_patient)
print ('Họ và tên bệnh nhân:', name_patient)
print ('Tuổi               :', age)

print ('---- CHỈ SỐ SINH HIỆU ----')
print ('Nhiệt độ cơ thể:', temperature, '°C')
print ('Nhịp tim       :', heart_rate , 'BPM')
print ('Cân nặng       :', weight     , 'kg')
print ('Khoa khám      :', department)

print ('===============================')
print ('Tiếp nhận bệnh nhân thành công.')
print ('-------------------------------')

print ('======= SYSTEM LOG =======')
print (type(age))
print (type(temperature))
print (type(heart_rate))
print (type(weight))
print ('==========================')