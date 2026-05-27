total_invoice = int(input("hãy nhập số lượng hóa đơn tỏng ca: "))
max = None
min = None
for i in range(1, total_invoice + 1):
    invoice = int(input(f"nhập giá trị hóa đơn thứ {i}: "))
    if max is None or invoice > max:
        max = invoice
    if min is None or invoice < min:
        min = invoice 

print(f"{max}")
print(f"{min}")

