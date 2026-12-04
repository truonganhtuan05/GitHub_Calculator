"""Giao diện dòng lệnh (CLI) cho ứng dụng máy tính đơn giản."""

from app.calculator import OPERATIONS, calculate, format_equation


def read_number(prompt: str) -> float:
    """Yêu cầu người dùng nhập một số hợp lệ, lặp lại nếu nhập sai định dạng."""
    while True:
        raw = input(prompt).strip()
        try:
            return float(raw)
        except ValueError:
            print("Giá trị không hợp lệ. Vui lòng nhập một số (ví dụ: 5 hoặc 3.5).")


def read_operator() -> str:
    """Yêu cầu người dùng chọn phép tính (+, -, *, /), 'h' xem lịch sử hoặc 'q' thoát."""
    valid_choices = list(OPERATIONS.keys()) + ["h", "q"]
    while True:
        op = input("Chọn phép tính (+, -, *, /), 'h' (lịch sử) hoặc 'q' (thoát): ").strip().lower()
        if op in valid_choices:
            return op
        print("Lựa chọn không hợp lệ. Vui lòng nhập +, -, *, /, h hoặc q.")


def show_history(history: list[str]) -> None:
    """In danh sách các phép tính đã thực hiện trong phiên làm việc."""
    if not history:
        print("Chưa có phép tính nào trong lịch sử.")
        return
    print("--- Lịch sử phép tính ---")
    for index, entry in enumerate(history, start=1):
        print(f"{index}. {entry}")


def main() -> None:
    """Vòng lặp chính của chương trình máy tính."""
    print("=== ỨNG DỤNG MÁY TÍNH PYTHON ===")
    print("Hỗ trợ 4 phép tính: Cộng (+), Trừ (-), Nhân (*), Chia (/)")
    history: list[str] = []

    while True:
        print()
        operator = read_operator()
        if operator == "q":
            print("Đã thoát chương trình. Tạm biệt!")
            break
        if operator == "h":
            show_history(history)
            continue

        a = read_number("Nhập số thứ nhất: ")
        b = read_number("Nhập số thứ hai: ")

        try:
            result = calculate(operator, a, b)
            equation = format_equation(operator, a, b, result)
            history.append(equation)
            print(f"Kết quả: {equation}")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()
