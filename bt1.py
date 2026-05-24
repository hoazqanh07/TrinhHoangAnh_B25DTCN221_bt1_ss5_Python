total = ""
branch = int(input("Nhập số lượng chi nhánh : "))
month =  3 
for i in range(1, branch+1):
    print(f"Chi nhánh {i} :")
    for j in range(1,4) : 
        a = float(input(f"Nhập doanh thu chi nhánh {i} , tháng {j} : "))
        total += (f"Chi nhánh {i} , tháng {j} : {a} triệu đồng\n")
    print()
print(total)