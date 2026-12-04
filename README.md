# Ứng dụng Máy tính Đơn giản (GitHub_Calculator)

Đồ án môn **Hệ phân tán** — Đề tài: **Tìm hiểu GitHub và ứng dụng trong quản lý mã nguồn phần mềm**.

## Mục tiêu
- Xây dựng ứng dụng máy tính dòng lệnh (CLI) đơn giản bằng Python với 4 phép tính cơ bản: cộng (`+`), trừ (`-`), nhân (`*`), chia (`/`).
- Viết kiểm thử đơn vị (`unittest`) cho các phép tính và trường hợp biên (như chia cho `0`).
- Minh họa quy trình quản lý mã nguồn phân tán bằng Git và GitHub: tạo nhánh (`branch`), `commit`, `push`, `Pull Request`, xử lý xung đột (`merge conflict`) và tích hợp kiểm thử tự động với GitHub Actions.

## Cấu trúc thư mục

```text
GitHub_Calculator/
├── .github/
│   └── workflows/
│       └── ci.yml           # Tự động chạy unit test trên GitHub Actions
├── app/
│   ├── __init__.py          # Khai báo package app
│   ├── calculator.py        # Các hàm xử lý 4 phép tính (+, -, *, /)
│   └── main.py              # Giao diện dòng lệnh (CLI) cho người dùng
├── tests/
│   ├── __init__.py          # Khai báo package tests
│   └── test_calculator.py   # Bộ kiểm thử đơn vị (unittest)
├── docs/
│   └── screenshots/         # Lưu ảnh chụp màn hình quá trình thực hành Git/GitHub
├── .gitignore               # Loại trừ file tạm, cache Python và thư mục mau/
└── README.md                # Tài liệu hướng dẫn dự án
```

## Yêu cầu môi trường
- Python 3.10 trở lên (chỉ sử dụng thư viện chuẩn, không cần cài thêm gói ngoài).
- Git.

## Cách chạy ứng dụng
Tại thư mục gốc `GitHub_Calculator`:

```bash
python -m app.main
```

## Cách chạy kiểm thử (Unit Test)
Tại thư mục gốc `GitHub_Calculator`:

```bash
python -m unittest discover -s tests -v
```

## Lịch sử phát triển

- Phiên bản 1.0: Khởi tạo chương trình máy tính Python.
- Hỗ trợ các phép tính cộng, trừ, nhân và chia.
- Kiểm tra lỗi khi chia cho 0.
- Sử dụng Git và GitHub để quản lý mã nguồn.
- Sử dụng GitHub Actions để tự động kiểm thử chương trình.
