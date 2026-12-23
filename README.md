# Bài 5 · Quy ước cho device-api

**Phan Văn Đạt · CNTT1 · AIDD Session 06**

- [Bài làm AGENTS.md](ex5/starter/device-api/AGENTS.md) và [bản giống hệt ở gốc repo](AGENTS.md)
- [Mã nguồn, dữ liệu và kiểm thử](ex5/starter/device-api/)
- [Đề bài](ex5/README.md), [phiếu từng bước](ex5/steps.md) và [tin nhắn nhóm](ex5/starter/team-messages.md)

## Tự kiểm sau khi tải về

Cần Git, Node.js 22 trở lên, npm và Python 3.10 trở lên. Tại thư mục gốc chạy lệnh sau.

```sh
python verify.py
```

Trên Windows có thể dùng `py -3 verify.py`. Kết quả mong đợi là **16/16 mục đạt**.

GitHub lưu các tệp của device-api trong repo bài nộp. Bộ kiểm yêu cầu device-api có lịch sử Git riêng. Vì vậy verify.py dùng script của đề để dựng hai commit gốc trong thư mục tạm, chép mã nguồn đã nộp vào đó rồi chạy [check.py](ex5/check.py) với tùy chọn `--part 2`. Thư mục bài nộp được giữ nguyên.

## Đối chiếu hai lệnh npm

Trong `ex5/starter/device-api`, chạy `npm test` để xem 11 bài kiểm thử chức năng đều qua. Tiếp theo chạy `npm run check`. Lệnh này phải trả mã thoát 1 vì phát hiện bốn lỗi đặt tên ở hai tệp, một đường dẫn route và một hàm xử lý. Đề yêu cầu giữ nguyên các lỗi đó để kiểm tra hiệu quả của quy ước.
