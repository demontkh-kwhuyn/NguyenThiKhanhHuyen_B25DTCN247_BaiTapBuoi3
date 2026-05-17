
mang = []
while True:
    # 1. In menu ra màn hình
    print("\n========== MENU ==========")
    print("1. Nhập vào mảng")
    print("2. Hiển thị mảng")
    print("3. Thêm phần tử")
    print("4. Sửa phần tử")
    print("5. Xóa phần tử")
    print("6. Thoát")
    
    # Lấy lựa chọn từ người dùng
    luon_chon = input("Lựa chọn của bạn: ")

    # Chức năng 1: Nhập vào mảng
    if luon_chon == "1":
        so_luong = int(input("Nhập số lượng phần tử muốn thêm: "))
        for i in range(so_luong):
            gia_tri = int(input("Nhập giá trị: "))
            mang.append(gia_tri)
        print("Đã nhập xong!")

    # Chức năng 2: Hiển thị mảng
    elif luon_chon == "2":
        if len(mang) == 0:
            print("Mảng đang rỗng!")
        else:
            print("Mảng hiện tại là:", mang)

    # Chức năng 3: Thêm phần tử vào vị trí bất kỳ
    elif luon_chon == "3":
        vi_tri = int(input("Nhập vị trí muốn thêm: "))
        gia_tri = int(input("Nhập giá trị muốn thêm: "))
        mang.insert(vi_tri, gia_tri)
        print("Thêm thành công!")

    # Chức năng 4: Sửa phần tử
    elif luon_chon == "4":
        vi_tri = int(input("Nhập vị trí cần sửa: "))
        gia_tri = int(input("Nhập giá trị mới: "))
        mang[vi_tri] = gia_tri
        print("Sửa thành công!")

    # Chức năng 5: Xóa phần tử
    elif luon_chon == "5":
        vi_tri = int(input("Nhập vị trí cần xóa: "))
        mang.pop(vi_tri) 
        print("Xóa thành công!")

    # Chức năng 6: Thoát chương trình
    elif luon_chon == "6":
        print("Tạm biệt!")
        break 
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")
