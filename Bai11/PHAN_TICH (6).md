# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm              | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                                                    | Trả về trong các bẫy                                                                |
| ----------------- | ---------------------------- | ------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| `digits_value`  | str                          | Số nguyên                                                              | Trả về None nếu chuỗi rỗng hoặc chứa ký tự không phải chữ số               |
| `parse_amount`  | str                          | Số nguyên sau khi bỏ khoảng trắng, chữ đ ở cuối và các dấu . | Trả về None nếu chuỗi rỗng, chỉ có chữ đ, nhóm dấu chấm sai                 |
| `total_amounts` | list                         | Tổng tiền hợp lệ, số dòng không hợp lệ                          | Dòng sai không được cộng vào tổng mà chỉ làm tăng số dòng không hợp lệ |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi         | digits_value                                                                                                                                                                     | total_amounts                                                                                                                                                      |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Cơ sở           | Chuỗi rỗng trả về None. Khi chuỗi chỉ có một ký tự, nếu ký tự đó là chữ số thì trả về giá trị tương ứng trong DIGITS; nếu không thì trả về None.  | Khi index >= len(texts), nghĩa là đã xử lý hết danh sách, trả về (0, 0).                                                                                 |
| Phần ghép       | Đọc chuỗi bỏ chữ số cuối trước. Nếu kết quả làNone thì trả về None. Nếu hợp lệ, lấy giá trị phần trước nhân 10 rồi cộng giá trị chữ số cuối.    | Gọi đệ quy xử lý các dòng phía sau. Nếu dòng hiện tại hợp lệ thì cộng số tiền vào tổng; nếu không hợp lệ thì tăng số dòng sai lên 1.  |
| Tiến về cơ sở | Mỗi lần gọi bỏ đi một chữ số cuối bằng cách dùng digits[:-1], nên chuỗi ngắn dần cho đến khi còn một chữ số hoặc rỗng.                                   | Mỗi lần gọi tăng index lên 1, tiến dần đến vị trí bằng độ dài danh sách.                                                                           |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào



| Lời gọi | Chuỗi được xử lý | Kết quả                                                          |
| --------- | ---------------------- | ------------------------------------------------------------------ |
| Lần 1    | "305"                  | Gọi tiếp digits_value("30"), sau đó cộng chữ số cuối là 5 |
| Lần 2    | "30"                   | Gọi tiếp digits_value("3"), sau đó cộng chữ số cuối là 0  |
| Lần 3    | "3"                    | Trường hợp cơ sở, trả về 3                                  |

## 4. Các bước của parse_amount

Bước 1: Bỏ khoảng trắng ở hai đầu chuỗi

Bước 2: Bỏ chữ đ ở cuối chuỗi nếu có

Bước 3: Kiểm tra cấu trúc các nhóm chữ số

Bước 4: Kiểm tra và đọc chữ số.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

Cách 1: Bỏ chữ số cuối

value("305") = value("30") × 10 + 5

Cách 2: Bỏ chữ số đầu

value("305") = 3 × 10² + value("05")

## 6. Độ phức tạp
