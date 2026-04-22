def chuyen_doi_nhiet_do():
    print("\n--- CHUYỂN ĐỔI NHIỆT ĐỘ ---")
    print("1. Độ C sang độ F")
    print("2. Độ F sang độ C")
    
    lua_chon = input("Chọn loại chuyển đổi (1/2): ")
    
    while True:
        try:
            if lua_chon == '1':
                c = float(input("Nhập độ C: "))
                f = c * 1.8 + 32
                print(f"==> {c}°C = {f:.2f}°F") 
                break
            elif lua_chon == '2':
                f = float(input("Nhập độ F: "))
                c = (f - 32) / 1.8
                print(f"==> {f}°F = {c:.2f}°C")
                break
            else:
                print("Lựa chọn không hợp lệ!")
                break
        except ValueError:
            print("Chỉ có thể nhập bằng số, vui lòng nhập lại.")

def chuyen_doi_tien_te():
    print("\n--- CHUYỂN ĐỔI USD SANG VND ---")
    while True:
        try:
            usd = float(input("Nhập số tiền USD: "))
            if usd < 0:
                print("Lỗi: Số tiền không thể âm!")
                continue
            break
        except ValueError:
            print(" Lỗi: Tiền USD phải là số. Hãy nhập lại!")

    while True:
        try:
            ty_gia = float(input("Nhập tỷ giá (1 USD = ? VND): "))
            if ty_gia <= 0:
                print("Lỗi: Tỷ giá phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print(" Lỗi: Tỷ giá phải là số. Hãy nhập lại!")

    vnd = usd * ty_gia
    print(f"==> {usd} USD = {vnd:,.0f} VND")

def main():
    while True:
        print("\n==============================")
        print("   ỨNG DỤNG CHUYỂN ĐỔI TỔNG HỢP")
        print("1. Chuyển đổi Nhiệt độ")
        print("2. Chuyển đổi Tiền tệ")
        print("3. Thoát")
        print("==============================")
        
        muc_dich = input("Mời chọn (1-3): ")
        if muc_dich == '1':
            chuyen_doi_nhiet_do()
        elif muc_dich == '2':
            chuyen_doi_tien_te()
        elif muc_dich == '3':
            print("Tạm biệt!")
            break
        else:
            print("Không tồn tại chức năng cho thao tác vừa rồi, vui lòng chọn từ 1 đến 3.")

if __name__ == "__main__":
    main()