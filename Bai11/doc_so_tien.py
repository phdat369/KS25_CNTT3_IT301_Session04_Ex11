"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""


DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chỉ gồm chữ số, ví dụ "2024" thành 2024; chuỗi rỗng hoặc có ký tự khác chữ số trả về None."""
    if digits == "":
        return None
    if len(digits) == 1:
        if digits[0] in DIGITS:
            return DIGITS.index(digits[0])
        return None
    previous_value = digits_value(digits[:-1])
    if previous_value is None:
        return None
    last_digit = digits[-1]
    if last_digit not in DIGITS:
        return None
    return previous_value * 10 + DIGITS.index(last_digit)


def parse_amount(text):
    """Số tiền (số nguyên) từ chuỗi người dùng nhập, ví dụ " 1.234.567đ " thành 1234567; không hợp lệ trả về None."""
    text = text.strip()
    if text.endswith("đ"):
        text = text[:-1].strip()
    if text == "":
        return None
    groups = text.split(".")
    if len(groups[0]) < 1 or len(groups[0]) > 3:
        return None
    for i in range(1, len(groups)):
        if len(groups[i]) != 3:
            return None
    digits = "".join(groups)
    return digits_value(digits)


def total_amounts(texts):
    """Bộ (tổng các số tiền hợp lệ, số dòng không hợp lệ) của list chuỗi texts."""
    def calculate(index):
        if index >= len(texts):
            return (0, 0)
        amount = parse_amount(texts[index])
        remaining_total, remaining_invalid = calculate(index + 1)
        if amount is None:
            return (remaining_total, remaining_invalid + 1)
        return (remaining_total + amount, remaining_invalid)
    return calculate(0)


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
