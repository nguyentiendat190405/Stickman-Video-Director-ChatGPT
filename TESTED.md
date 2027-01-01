# Kiểm tra bản di động 0.8

Đã chạy trong thư mục đóng gói riêng trên Linux với môi trường Python, Node và trọng số cài sẵn. Chưa thử máy trắng hay đăng nhập ChatGPT khác.

- Ba bộ vẽ qua kiểm tra toàn vẹn. Có 8 tệp minh họa gốc tách riêng theo EXTERNAL.json. Bản chính dùng các tham chiếu đã đóng gói.
- 11 kiểm thử hồi quy chạy thành công. Đã xác minh 16 tệp mô hình giọng có sẵn trên máy.
- Đã tạo một kịch bản mới hai câu, thu giọng, tạo đồng hồ, dàn cảnh 16:9 bằng Stage và xuất thử 150 khung có âm thanh. Kiểm tra thời lượng và phụ đề chạy được không cần 8 tệp ngoài. Xem docs/portable-test.json và docs/example-shots.json. ASR chép sai 4 đơn vị, nhất là tên Nam, nên cần nghe lại khi làm phim mới.
- Đã kiểm tra cảnh mở đầu B11, thử render khung B6 và tái trộn âm thanh B6, B13 từ tài sản đi kèm. Ba phim dài đã giải mã bằng FFmpeg. Thời lượng hai luồng trong từng tệp khớp nhau. Phép đo này không xác nhận từng âm vị khớp khẩu hình.
- Không chạy lại cả ba phim từ đầu trong bản sao. Chất lượng từng phim phụ thuộc kịch bản và cách biên đạo. Không có chứng nhận tự động về phong cách hoặc chất lượng diễn xuất.
