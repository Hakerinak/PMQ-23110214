def nhap_du_lieu():
    danh_sach_hang = []
    print("--- NHẬP HÀNG HÓA (Nhập 'q' tại tên món để dừng) ---")
    
    while True:
        ten = input("\nNhập tên hàng hóa: ").strip()

        if ten.lower() == 'q':
            break
            
        if ten == "":
            print("Tên hàng hóa không được để trống!")
            continue

        trung_lap = False
        for item in danh_sach_hang:
            if item['ten'].lower() == ten.lower():
                trung_lap = True
                break
        
        if trung_lap:
            print(f" Thông báo: '{ten}' đã có trong danh sách rồi. Vui lòng nhập tên hàng hóa khác!")
            continue
        while True:
            try:
                gia_input = input(f"Nhập giá tiền cho '{ten}': ")
                gia = float(gia_input)
                
                danh_sach_hang.append({"ten": ten, "gia": gia})
                break 
            except ValueError:
                print(f"'{gia_input}' không phải là số. Vui lòng nhập lại giá tiền!")

    return danh_sach_hang
def xu_ly_du_lieu(ds):
    if not ds: return 0, None
    tong_tien = sum(item['gia'] for item in ds)
    mon_dat_nhat = max(ds, key=lambda x: x['gia'])
    return tong_tien, mon_dat_nhat

def xuat_file(ds, tong, dat_nhat, ten_file="ket_qua.txt"):
    try:
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write("--- DANH SÁCH ĐÃ NHẬP ---\n")
            for item in ds:
                f.write(f"{item['ten']}: {item['gia']}\n")
            f.write("-" * 20 + f"\nTổng cộng: {tong}")
            if dat_nhat:
                f.write(f"\nMón hàng đắt nhất: {dat_nhat['ten']} ({dat_nhat['gia']})")
        print(f"\n Đã lưu kết quả vào file '{ten_file}'")
    except Exception as e:
        print(f"Lỗi: {e}")

def main():
    ds = nhap_du_lieu()
    if ds:
        tong, dat_nhat = xu_ly_du_lieu(ds)
        xuat_file(ds, tong, dat_nhat)
    else:
        print("Không tìm thấy dữ liệu.")

if __name__ == "__main__":
    main()