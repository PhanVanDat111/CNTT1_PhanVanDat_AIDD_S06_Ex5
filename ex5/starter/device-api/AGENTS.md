## Lệnh

- `npm start` mở API tại http://localhost:3000/devices theo cấu hình mặc định.
- `npm test` chạy các bài kiểm thử chức năng.
- `npm run check` chạy kiểm thử và kiểm tên tệp, route, hàm xử lý. Lệnh này phải qua trước khi báo xong.

## Cấu trúc thư mục

- `src/server.js` chứa bảng định tuyến. `src/routes/devices.js` chứa các hàm xử lý thiết bị.
- `src/lib/text.js` xử lý mã thiết bị và tên người. `src/lib/reply.js` đọc yêu cầu và trả JSON.
- `src/store/device_store.js` đọc và ghi sổ mượn. `test/` chứa các bài kiểm thử.

## Quy ước code

- Tên tệp dùng chữ thường, nối từ bằng dấu gạch dưới như `device_store.js`. Tệp kiểm thử theo cùng quy tắc và có đuôi `.test.js`, ví dụ `device_store.test.js`.
- Đường dẫn route dùng chữ thường, nối từ bằng dấu gạch ngang như `/devices/borrow-history`. Đặt route cố định trước `/devices/:code` để tránh khớp nhầm mã.
- Viết hàm xử lý route thiết bị trong `src/routes/devices.js`, đặt tên bắt đầu bằng `on` rồi viết hoa chữ đầu của động từ như `onListDevices`. Đăng ký trong bảng `routes` của `src/server.js`.
- Dùng lại `normalizeCode` để chuẩn hóa mã, `compareCode` để xếp mã (`LT-2` trước `LT-10`) và `sameName` để so tên người. Không viết lại các hàm này.
- Khi thành công, gọi `reply(res, status, data)` để trả JSON dạng `{"ok":true,"data":[]}`.
- Khi có lỗi, gọi `replyError(res, status, code, message)` để trả JSON dạng `{"ok":false,"code":"DEVICE_NOT_FOUND","message":"Không có thiết bị LT-9"}`.

## Không được làm

- Không sửa tay hoặc ghi thử vào `data/devices.json` vì đây là sổ mượn thật của nhóm. Dùng bản sao tạm khi kiểm thử.
- Không sửa `scripts/check_names.js` để bỏ qua lỗi vì cả nhóm dùng chung bộ kiểm tên này. Sửa tên vi phạm.
- Không cài thêm gói npm vì dự án chỉ dùng thư viện có sẵn của Node.js.
- Không tự commit vì Nam cần xem diff trước khi quyết định ghi nhận thay đổi.
