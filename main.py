# Yêu cầu 1:  CHo người dùng nhập vào 2 số a , b, kiểm tra số lớn nhất trong 2 số
# a = int(input("Nhập số a: "));
# b = int(input("Nhập số b: "));

# if (a > b):
#     print(f"Số {a} lớn nhất");
# else:
#     print("Số",b,"lớn nhất");
# Yêu cầu 2: Cho người dùng nhập vào 1 số nguyên dương
# Dùng toán tử 3 ngôi kiểm tra. Nếu như lớn hơn 20 thì in ra là "Đúng"
# Ngược lại in ra "Sai"
# n = int(input("Nhập số nguyên dương :"))
# if n < 0 :
#     print("Số nhập vào không phải số nguyên dương")
# else :
#     print("Đúng") if n > 20 else print("Sai")
# Yêu cầu 3: Cho người dùng nhập vào 1 số trong khoảng từ (2 - > 8)
# tương ứng sẽ in ra màn hình với Thứ tương ứng (Tiếng anh).
# Lưu ý: Sẽ dùng match case


# Vòng lặp FOR: 
# for i in range(1, 6, 2):
#     print(i, end="")
# Vòng lặp while
# i = 1
# while (i < 11):
#     print(i)
#     i += 1
# Yêu cầu 3: In ra các số chẵn từ 1 tới 10, lưu ý bỏ qua số 4
# i = 2
# while (i <= 10):
#     if (i == 4):
#         i += 2
#         continue
#     print(i)
#     i += 2
# Yêu cầu 4: Cho người dùng nhập vào 1 số, nếu như số đó không phải số
# nguyên dương, bắt nhập lại. Và in số vừa nhập ra màn hình
# Cách 1
# while True:
#     num = int(input("Nhập vào 1 số nguyên dương:"))
#     if num > 0:
#         print(f"Số nguyên dương là {num}")
#         break  
#     print("Không phải số nguyên dương. Nhập lại")
# Cách 2:
# num = -1
# while (num < 0):
#     num = int(input("Nhập vào 1 số nguyên dương:"))

# print(f"Số nguyên dương là {num}")

#Yêu cầu 5: Cho 2 số a b cho trước, tìm UCLN ủa 2 số.
# 8 / 4
# B1: Tim ra số nhỏ hơn trong 2 số
# B2: Lặp từ 1 đến min
# B3: Kiểm tra nếu a và b đều chia hết cho số đó thì số đó là ucln
# a = 12; b = 9
# if a > b:
#     min = b
# else:
#     min = a
# for i in range(min, 1, -1):
#     if (a % i == 0 and b % i == 0):
#         print("UCLN là",i)
#         break
# Yêu cầu: Tìm bội chung nhỏ nhất của 2 số

# a = 6; b = 9 
# # Việc đầu tiên: Tìm ra số lớn hơn trong 2 số (max)
# if a > b:
#     max = a
# else:
#     max = b
# while True:
#     if (max % a == 0 and max % b == 0):
#         print("BCNN là", max)
#         break
#     max = max + 1

# min_num = 0
# if a > b:
#     min_num =a
# else:
#     min_num = b
# max_num = a * b
# i = min_num
# for i in range(i,max_num,1):
#     if i%a == 0 and i % b == 0 :
#         print("S=BCNN: ",i,)
#         break

# Cho biểu thức 2a + b = 10, a và b là 2 số nguyên dương
# a = (10 - b)/2
# Tìm a và b thỏa mãn phương trình
# Dùng for để duyệt b chạy từ 1 đến 10
# for i in range(1, 11, 1):
#     a = (10 - i)/2 # 3.5
#     if (a % ((10 - i)//2) == 0):   
#         print(f"A = {a} - B = {i}")

# for i in range(1, 11, 1):
#     a = (10 - i)/2 # 3.5
#     if (a == int(a)):  
#         print(f"A = {a} - B = {i}")
