import random

def doc_ky_luc(ten_file="ky_luc.txt"):
    """Đọc số lần đoán ít nhất từ file."""
    try:
        with open(ten_file, "r") as f:
            return int(f.read())
    except (FileNotFoundError, ValueError):
        return 999 

def luu_ky_luc(diem, ten_file="ky_luc.txt"):
    """Lưu kỷ lục mới vào file."""
    with open(ten_file, "w") as f:
        f.write(str(diem))

def cung_cap_goi_y(so_bi_mat):
    """Đưa ra một gợi ý ngẫu nhiên về con số."""
    goi_y_list = []
    
    if so_bi_mat % 2 == 0:
        goi_y_list.append("Số đó là một số CHẴN.")
    else:
        goi_y_list.append("Số đó là một số LẺ.")
    if so_bi_mat % 10 == 0:
        goi_y_list.append("Số đó là một số tròn chục.")
    else:
        goi_y_list.append("Số đó không tròn chục.")

    return random.choice(goi_y_list)

def choi_game():
    so_bi_mat = random.randint(1, 100)
    so_luot_toi_da = 7
    ky_luc_cu = doc_ky_luc()
    
    print("\n========================================")
    print("   CHÀO MỪNG ĐẾN VỚI TRÒ CHƠI ĐOÁN SỐ")
    print(f"   Máy đã chọn 1 số từ 1-100. Bạn có {so_luot_toi_da} lượt.")
    if ky_luc_cu != 999:
        print(f"   Kỷ lục hiện tại: {ky_luc_cu} lần đoán.")
    print("========================================")

    for luot in range(1, so_luot_toi_da + 1):
        while True:
            try:
                print(f"\nLượt {luot}/{so_luot_toi_da}:")
                doan = int(input("Nhập con số bạn đoán: "))
                break
            except ValueError:
                print("Vui lòng nhập một con số nguyên!")

        if doan == so_bi_mat:
            print(f"🎉 CHÚC MỪNG! Bạn đã đoán đúng số {so_bi_mat} ở lượt thứ {luot}!")

            if luot < ky_luc_cu:
                print(f"Kỷ lục mới: ({ky_luc_cu} lượt)!")
                luu_ky_luc(luot)
            return
        
        elif doan < so_bi_mat:
            print("Số cần tìm LỚN HƠN số bạn vừa đoán.")
        else:
            print("Số cần tìm NHỎ HƠN số bạn vừa đoán.")

        if luot in [3, 5]:
            print(f"💡 GỢI Ý: {cung_cap_goi_y(so_bi_mat)}")

    print(f"\ Hết lượt! Số bí mật là: {so_bi_mat}")

if __name__ == "__main__":
    while True:
        choi_game()
        tiep_tuc = input("\nChoi lại? (y/n): ").lower()
        if tiep_tuc != 'y':
            print("Cảm ơn bạn đã chơi. Tạm biệt!")
            break