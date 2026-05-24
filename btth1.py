original_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if original_amount >= 500000:
    discount_amount = int(original_amount * 0.1)
else:
    discount_amount = 0
final_amount = original_amount - discount_amount
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {discount_amount} VND")
print(f"Tổng tiền khách phải trả: {final_amount} VND")