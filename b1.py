# phân tích lỗi:
# 1. Lệnh delivery_orders.insert(0, "GE000") chèn đơn hàng “GE000” vào đầu danh sách và đẩy toàn bộ phần tử cũ sang phải.
# 2. Dòng delivery_orders[1] = "GE002-UPDATED" sửa sai vì sau khi chèn “GE000”, vị trí của “GE002” không còn nằm ở index 1 nữa.
# 3. Sau khi chèn “GE000”, đơn hàng “GE002” nằm ở index 2.
# 4. Lệnh delivery_orders.remove(3) gây lỗi vì remove() yêu cầu giá trị để xóa, nhưng danh sách không chứa giá trị số 3.
# 5. Phương thức remove() xóa phần tử theo giá trị chứ không xóa theo vị trí.
# 6. Để xóa đơn hàng “GE003-CANCEL”, cần viết delivery_orders.remove("GE003-CANCEL").
# 7. Phương thức pop() xóa phần tử cuối danh sách và trả về phần tử vừa bị xóa.
# 8. Chương trình báo lỗi khi in transferred_order vì biến này chưa được gán giá trị trước đó.
# 9. Để lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết transferred_order = delivery_orders.pop().

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
