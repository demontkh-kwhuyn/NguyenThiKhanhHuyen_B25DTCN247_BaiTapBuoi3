import sys

# 1. Nhập và kiểm tra số lượng phần tử n
try:
    n = int(input("Nhập n = "))
except ValueError:
    print("Vui lòng nhập một số nguyên!")
    sys.exit()

# 2. Xử lý trường hợp mảng không có phần tử
if n <= 0:
    print("Không có ký tự số")
else:
    # 3. Nhập các ký tự vào mảng
    mang_ky_tu = []
    print(f"Nhập lần lượt {n} ký tự:")
    for i in range(n):
        ky_tu = input(f"Nhập ký tự thứ {i+1}: ")[0]
        mang_ky_tu.append(ky_tu)

    # 4. Duyệt mảng và lọc ra các ký tự số
    cac_ky_tu_so = [c for c in mang_ky_tu if c.isdigit()]

    # 5. In kết quả ra màn hình theo đúng mẫu
    print("\n[Kết quả hiển thị]")
    if len(cac_ky_tu_so) == 0:
        print("Không có ký tự số")
    else:
        print(*cac_ky_tu_so)
