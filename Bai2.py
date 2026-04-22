def chuan_hoa_ten(ho_ten):

    cac_tu = ho_ten.split()
    
    ten_chuan = " ".join(tu.capitalize() for tu in cac_tu)
    
    return ten_chuan

def lay_ten_de_sap_xep(ho_ten):

    cac_tu = ho_ten.split()
    if not cac_tu:
        return ""
    return cac_tu[-1]

def main():
    danh_sach_tho = [
        "  nguYen vaN  a ", 
        "tRAn tHi b", 
        "  le   thi    Dung ", 
        "Hoang  Van   Chien",
        "  pHAm   anH  tuan "
    ]
    
    danh_sach_chuan = [chuan_hoa_ten(ten) for ten in danh_sach_tho]
    print("Danh sách khách hàng sau khi chuẩn hóa:")
    for ten in danh_sach_chuan:
        print(f" - '{ten}'")
        
    danh_sach_chuan.sort(key=lay_ten_de_sap_xep)
    
    print("\nDanh sách khách hàng được chuẩn hóa sau khi sắp xếp theo Tên (A-Z):")
    for ten in danh_sach_chuan:
        print(f" * {ten}")

if __name__ == "__main__":
    main()