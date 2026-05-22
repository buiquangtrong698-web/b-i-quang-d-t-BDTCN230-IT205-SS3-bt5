for thongtin in range(1,3):
    id = input("nhap id nhan vien : ")
    fullname = input("nhap ten nhan vien : ")
    salary = int(input("nhap lương nhan vien : "))
    if salary < 0 :
        print("luong khong the la so am ")
        continue
    kpi_score = float(input("nhap kpi cua nhan vien : "))
    if (kpi_score <= 1 or kpi_score >= 5):
        print("loi diem kpi phai trong khoang 1.0 den 5.0")
        continue
    experience = int(input("nhap năm kinh nghiem : "))
    if (experience <=0 ):
         print("experience phải lớn hơn hoặc bàng 0")
         continue
    
    print("=============================")
    print("-----e-profile cap nhat------")
    print("=============================")
    print(f"id : {id}")
    print(f"name : {fullname}")
    print(f"salary : {salary} vnd")
    print(f"kpi_scory : {kpi_score}")
    print(f"experience : {experience} years")

    print("=============================")
    print("--------it system log--------")
    print("=============================")
    print(type(id))
    print(type(fullname))
    print(type(salary))
    print(type(kpi_score))
    print(type(experience))