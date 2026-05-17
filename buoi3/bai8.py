import sys

# 1. Nhập và kiểm tra số lượng phần tử n
try:
    n = int(input("Nhập n = "))
except ValueError:
    print("Vui lòng nhập một số nguyên!")
    sys.exit()

# 2. Xử lý các trường hợp đặc biệt của n ban đầu
if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Không phải dãy số fibonacci")
else:
    # 3. Nhập các phần tử vào mảng
    mang = []
    print(f"Nhập {n} số nguyên cho mảng:")
    for i in range(n):
        while True:
            try:
                so = int(input(f"Nhập phần tử thứ {i+1}: "))
                mang.append(so)
                break
            except ValueError:
                print("Vui lòng chỉ nhập số nguyên hợp lệ!")

    # 4. Kiểm tra điều kiện dãy số Fibonacci
    print("\n[Kết quả hiển thị]")
    

    la_fibonacci = True

    if n < 3:
        if n == 1 and mang[0] not in [0, 1]:
            la_fibonacci = False
        elif n == 2 and mang[:2] not in [[0, 1], [1, 1]]:
            la_fibonacci = False
    else:

        if mang[0] == 0 and mang[1] != 1:
            la_fibonacci = False
        

        for i in range(2, n):
            if mang[i] != mang[i-1] + mang[i-2]:
                la_fibonacci = False
                break

    # 5. In kết quả đầu ra
    if la_fibonacci:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")
