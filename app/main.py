"""Giao diện dòng lệnh (CLI) cho ứng dụng máy tính đơn giản."""

from app.calculator import OPERATIONS, calculate


def read_number(prompt: str) -> float:
    """Yêu cầu người dùng nhập một số hợp lệ, lặp lại nếu nhập sai định dạng."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Giá trị không hợp lệ. Vui lòng nhập một số (ví dụ: 5 hoặc 3.5).")


def read_operator() -> str:
    """Yêu cầu người dùng chọn phép tính (+, -, *, /) hoặc 'q' để thoát."""
    valid_choices = list(OPERATIONS.keys()) + ["q"]
    while True:
        op = input("Chọn phép tính (+, -, *, /) hoặc 'q' để thoát: ").strip().lower()
        if op in valid_choices:
            return op
        print("Lựa chọn không hợp lệ. Vui lòng nhập +, -, *, / hoặc q.")


def format_number(value: float) -> str:
    """Hiển thị số nguyên gọn gàng nếu phần thập phân bằng 0 (ví dụ 8.0 -> 8)."""
    if value.is_integer():
        return str(int(value))
    return str(value)


def main() -> None:
    """Vòng lặp chính của chương trình máy tính."""
    print("=== ỨNG DỤNG MÁY TÍNH PYTHON ===")
    print("Hỗ trợ 4 phép tính: Cộng (+), Trừ (-), Nhân (*), Chia (/)")

    while True:
        print()
        operator = read_operator()
        if operator == "q":
            print("Đã thoát chương trình. Tạm biệt!")
            break

        a = read_number("Nhập số thứ nhất: ")
        b = read_number("Nhập số thứ hai: ")

        try:
            result = calculate(operator, a, b)
            print(
                f"Kết quả: {format_number(a)} {operator} {format_number(b)} = {format_number(result)}"
            )
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
