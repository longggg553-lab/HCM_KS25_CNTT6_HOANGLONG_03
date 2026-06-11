def xep_hang(tong_chi_tieu):
    if tong_chi_tieu < 5000000:
        return "Dong", 0
    elif tong_chi_tieu < 15000000:
        return "Bac", 2
    elif tong_chi_tieu < 30000000:
        return "Vang", 5
    else :
        return "Kim cuong", 10
    
def hien_thi_khach_hang(ds):
    if len(ds) == 0:
        print("Danh sach khach hang rỗng")
        return
    
    print("-" * 110)
    print(f"{'MA KH':<10}{'Ho ten':<25}{'SDT':<15}{'Chi tieu':>15}{'So lan':>10}{'CK':>8}{'Hang':>15}")
    print("-" * 110)

    for kh in ds:
        print(
            f"{kh['ma']:<10}"
            f"{kh['ten']:<25}"
            f"{kh['sdt']:<15}"
            f"{kh['tong_chi_tieu']:>15}"
            f"{kh['so_lan_mua']:>10}"
            f"{str(kh['chiet khau']) + '%'>8}"
            f"{kh['hang']:>15}"
        )

def them_khach_hang(ds):
    ma = input("Nhap ma khach hang: ").strip()
    while ma == "":
        ma = input("Nhap lai ma khach hang: ").strip()

        for kh in ds:
            if kh["ma"] == ma:
                print("Ma khach hang da ton tai")
                return
            
    ten = input("Nhap ho ten: ").strip()
    while ten == "":
        ten = input("Nhap lai ten khach hang: ").strip()

    sdt = input("Nhap so dien thoai: ").strip()
    while sdt == "" or not sdt.isdigit():
        sdt = input("Nhap lai so dien thoai: ").strip()

    tong = input("Nhap tong chi tieu: ").strip()
    while not tong.isdigit():
        tong = input("Nhap lai tong chi tieu: ").strip()

    so_lan = input("Nhap so lan mua: ")
    while not so_lan.isdigit():
        so_lan = input("Nhap lai so lan mua: ")   

    tong = int(tong)
    so_lan = int(so_lan)

    hang, chiet_khau = xep_hang(tong)

    ds.append({
        "ma": ma,
        "ten": ten,
        "sdt": sdt,
        "tong_chi_tieu": tong,
        "so_lan_mua": so_lan,
        "chiet_khau": chiet_khau,
        "hang": hang
    })

    print("Them Khach hang thanh cong")

def cap_nhat_khach_hang(ds):
    ma = input("Nhap ma khach hang: ")

    for kh in ds:
        if kh["ma"] == ma:
            sdt = input("Nhap so dien thoai moi: ")
            while sdt == "" or not sdt.isdigit():
                sdt = input("Nhap lai SDT: ")

            tong = input("Nhap tong chi tieu moi: ")
            while not tong.isdigit():
                tong = input("Nhap lai tong chi tieu: ")

            so_lan = input("Nhap so lan mua moi: ")
            while not so_lan.isdigit():
                so_lan = input("Nhap lai so lan mua: ")

            kh["sdt"] = sdt
            kh["tong_chi_tieu"] = int(tong)
            kh["so_lan_mua"] = int(so_lan)

            hang, chiet_khau = xep_hang(kh["tong_chi_tieu"])

            kh["hang"] = hang
            kh["chiet_khau"] = chiet_khau

            print("Cap nhat thanh cong")
            return
    print("Khong tim thay khach hang")

def tim_kiem_khach_hang(ds):
    tu_khoa = input("Nhap ma hoac ten can tim: ").lower()
    tim_thay = False

    for kh in ds:
        if tu_khoa == ["ma"].lower() or tu_khoa in kh["ten"].lower():
            if not tim_thay:
                print("-" * 110)
                print(f"{'MA KH':<10}{'Ho ten':<25}{'SDT':<15}{'Chi tieu':>15}{'So lan':>10}{'CK':>8}{'Hang':>15}")
                print("-" * 110)

            tim_thay = True

            print(
                f"{kh['ma']:<10}"
                f"{kh['ten']:<25}"
                f"{kh['sdt']:<15}"
                f"{kh['tong_chi_tieu']:>15}"
                f"{kh['so_lan_mua']:>10}"
                f"{str(kh['ma']) + '%':>8}"
                f"{kh['hang']:>15}"
            )

    if not tim_thay:
        print("Khong tim thay khach hang")

def main():

    while True:
        print("/n===== CRM KHACH HANG =====")
        print("1. Hien thi danh sach")
        print("2. Them khach hang")
        print("3. Cap nhat giao dich")
        print("4. Xoa Khach Hang")
        print("5. Tim kiem khach hang")
        print("6. Thong ke")
        print("7. Thoat")

        chon = input("Nhap lua chon: ")

        if chon == "1":
           print()
        elif chon == "2":
            them_khach_hang(ds)
        elif chon == "3":
            cap_nhat_khach_hang(ds)
        elif chon == "4":
            print()
        elif chon == "5":
            tim_kiem_khach_hang(ds)
        elif chon == "6":
            print()
        elif chon == "7":
            print("Tam Biet")
            break
        else:
            print("Lua chon khong hop le")

main()


        

    
    

            

    
