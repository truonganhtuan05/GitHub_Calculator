"""Các hàm xử lý 4 phép tính cơ bản cho ứng dụng máy tính."""


def add(a: float, b: float) -> float:
    """Trả về tổng của hai số a và b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Trả về hiệu của hai số a và b (a - b)."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Trả về tích của hai số a và b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Trả về thương của hai số a và b (a / b). Báo lỗi nếu b bằng 0."""
    if b == 0:
        raise ValueError("Không thể chia cho 0.")
    return a / b


# Ánh xạ ký hiệu phép tính sang hàm xử lý tương ứng
OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}


def calculate(operator: str, a: float, b: float) -> float:
    """Thực hiện phép tính dựa trên ký hiệu (+, -, *, /) và hai số a, b."""
    if operator not in OPERATIONS:
        raise ValueError(f"Phép tính không hợp lệ: '{operator}'. Chỉ hỗ trợ +, -, *, /.")
    return OPERATIONS[operator](a, b)


def format_number(value: float) -> str:
    """Hiển thị số nguyên gọn gàng nếu phần thập phân bằng 0 (ví dụ 8.0 -> 8)."""
    if float(value).is_integer():
        return str(int(value))
    return str(value)


def format_equation(operator: str, a: float, b: float, result: float) -> str:
    """Định dạng phép tính thành chuỗi dễ đọc (ví dụ: '10 + 5 = 15')."""
    return f"{format_number(a)} {operator} {format_number(b)} = {format_number(result)}"
