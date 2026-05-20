total_bills = int(input('Nhập số lượng hoá đơn trong ca: '))
max = 0
min = 0

for i in range(1,total_bills + 1):
    bill = int(input(f'Nhập giá trị hoá đơn thứ {i}: '))
    if i == 1:
        max = bill
        min = bill
    else:
        if bill > max:
            max = bill
        if bill < min:
            min_bill = bill

print('--- KẾT QUẢ KIỂM TOÁN RIKKEI STORE ---')
print(f'Hoá đơn có giá trị cao nhát: {max} VNĐ')
print(f'Hoá đơn có giá trị nhỏ nhất: {min} VNĐ')
