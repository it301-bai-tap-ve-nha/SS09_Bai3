# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không cần nhập thêm | In từng mẫu dạng <i>. <nội dung mẫu> và dòng Tổng: <n> mẫu | Danh sách mẫu rỗng in Chưa có mẫu in nào. |
| 2 | raw_text (kiểu str) | Đã thêm mẫu <k>. | Chuỗi rỗng hoặc dài hơn 200 ký tự in Lỗi: Mẫu in phải có từ 1 đến 200 ký tự; mẫu sai ngoặc hoặc nháy kép in Lỗi: kèm thông báo vị trí lỗi đầu tiên |
| 3 (2 cách kiểm tra) | sub_choice (1 hoặc 2), sample (kiểu str) | Cách 1 in Hợp lệ hoặc Không hợp lệ; Cách 2 in Hợp lệ hoặc thông báo lỗi chi tiết tại vị trí p | Nhập sai menu phụ in Lựa chọn không hợp lệ.; chuỗi rỗng hợp lệ vì không có ngoặc hay nháy kép mở thừa |
| Menu | choice (kiểu str) | Chạy chức năng 1 đến 3, chọn 4 in Đã lưu các mẫu in. Tạm biệt! rồi dừng | Nhập sai (chữ, số ngoài 1-4, Enter trống) in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. và hỏi lại |

## 2. Luồng chương trình

1. Gọi make_templates() để tạo danh sách templates gồm 3 mẫu in mặc định ban đầu.
2. Chạy vòng lặp vô hạn while True:
   - Gọi show_menu() để in 4 chức năng chính.
   - Đọc lựa chọn choice người dùng nhập từ bàn phím.
   - Nếu choice là 1: kiểm tra danh sách templates, nếu trống thì báo chưa có mẫu, ngược lại duyệt in kèm số thứ tự từ 1.
   - Nếu choice là 2: đọc chuỗi mẫu mới, gọi add_template để lọc khoảng trắng, kiểm tra độ dài 1 đến 200 ký tự bằng clean và kiểm tra cặp ngoặc bằng check_template; hợp lệ thì thêm vào cuối danh sách và báo số thứ tự mẫu vừa thêm, dính ValueError thì in Lỗi: kèm thông báo.
   - Nếu choice là 3: gọi check_menu() hỏi chọn 1 (dùng is_balanced báo nhanh) hoặc 2 (dùng check_template chỉ rõ vị trí lỗi đầu tiên).
   - Nếu choice là 4: in lời chào lưu mẫu in và dùng break thoát vòng lặp.
   - Trường hợp khác: báo lựa chọn không hợp lệ và lặp lại từ đầu.

## 3. Chạy tay check_template

Chạy tay với mẫu Giảm (10%] (dài 10 ký tự):

| Mẫu | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|---|---|---|---|
| Giảm (10%] | G, i, ả, m, dấu cách (1..5) | Rỗng | Ký tự thường, bỏ qua |
| Giảm (10%] | ( (vị trí 6) | ((, 6) | Gặp ngoặc mở, đẩy cặp ngoặc và vị trí 6 vào đỉnh ngăn xếp |
| Giảm (10%] | 1, 0, % (7..9) | ((, 6) | Ký tự thường, bỏ qua |
| Giảm (10%] | ] (vị trí 10) | Rỗng (sau khi pop) | Gặp ngoặc đóng ] nhưng đỉnh ngăn xếp là ( ở vị trí 6 nên dừng ngay và trả về lỗi không khớp tại vị trí 10 |

## 4. Big-O, bộ nhớ

- Độ phức tạp thời gian của check_template là O(n), với n là độ dài ký tự của chuỗi mẫu in. Hàm chỉ duyệt qua chuỗi đúng một lần từ trái sang phải; mỗi thao tác push, pop, peek, is_empty trên LinkedStack đều chỉ chỉnh sửa con trỏ head trong O(1).
- Độ phức tạp bộ nhớ phụ là O(n) trong trường hợp xấu nhất khi toàn bộ chuỗi đều là các dấu ngoặc mở liên tiếp (ví dụ (((...), khiến ngăn xếp LinkedStack phải cấp phát tối đa n đối tượng Node, mỗi Node lưu bộ giá trị (ký tự, vị trí) và con trỏ next.