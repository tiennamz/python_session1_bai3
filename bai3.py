'''
input là 
    Họ và tên bệnh nhân (str), 
    Mã bệnh án (str), 
    Khoa/Phòng khám chỉ định (str)
output là thông tin bệnh nhân theo format 

- trc tiên sẽ lấy thông tin nhập vào để lưu nó vào biến
- sau đó in ra mà hình với thông tin bà giá trị của biến

'''
print("nhap thong tin: ")
full_name = input("Nhap ten benh nhan: ")
id = input("Nhap ma benh an: ")
department = input("Nhap khoa kham: ")

print(f"Bệnh nhân: {full_name} - mã BA: {id} - chuyển tới: {department}")
