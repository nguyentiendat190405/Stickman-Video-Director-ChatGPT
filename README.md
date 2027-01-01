# Nét Kể 0.8

Ba phim hoạt hình tiếng Việt, ba cách kể chuyện. Dự án phát triển từ [Stickman Video Director của DoorlessAI](https://github.com/doorlessai/stickman-video-director) với giọng Việt, biên đạo theo nhịp thoại và kiểm tra đồng bộ.

| B6 Studio 62 | B11 Mind Games | B13 Deadpan History |
|---|---|---|
| [![Nam và Khang](docs/B6.gif)](videos/B6.mp4?raw=true) | [![Chiếc phong bì trống](docs/B11.gif)](videos/B11.mp4?raw=true) | [![Đà điểu](docs/B13.gif)](videos/B13.mp4?raw=true) |
| [Chiến dịch dọn phòng trong 15 phút](videos/B6.mp4?raw=true) | [Chiếc phong bì trống](videos/B11.mp4?raw=true) | [Cuộc chiến đà điểu 1932](videos/B13.mp4?raw=true) |
| 03:45,5 | 03:42 | 03:48,5 |

README hiển thị trích đoạn GIF. Mở tên phim để lấy bản xem nhẹ có tiếng. Gói đầy đủ có trình phát, ba phim HD, phụ đề, giọng từng câu và toàn bộ tệp dựng.

## Dùng trên ChatGPT

Tải [ZIP của repo](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/archive/refs/heads/main.zip), giải nén rồi chạy `python3 unpack.py` trong thư mục vừa giải nén. Lệnh ghép 27 phần, kiểm tra SHA-256 và khôi phục thư mục **NetKe**. Mở **NetKe/index.html** để xem phim, hoặc đọc [hướng dẫn cài và chạy](HOWTO.md). Có thể giao cả bước giải nén cho ChatGPT trong môi trường có chạy mã và cài được phụ thuộc.

> Giải nén và khôi phục Nét Kể. Đọc SYSTEM_PROMPT.md, SKILL.md, NETKE-MEMORY.md trong thư mục NetKe. Kiểm tra bộ dựng, dùng Nét Kể B6 làm video 16:9 có giọng tiếng Việt theo kịch bản bên dưới. Giữ nguyên cách vẽ của bộ gốc, đạo diễn cảnh mới theo lời thoại, kiểm tra hình tiếng trước khi xuất MP4 và SRT.

Thay B6 bằng B11 hoặc B13 để đổi phong cách. Chất lượng phụ thuộc kịch bản, cách chọn giọng và biên đạo. Tài khoản mới cần môi trường cài được các thư viện và trọng số giọng.

## Xem mã nguồn

[Phần mã để đọc trên GitHub](source) gồm [B6](source/projects/clean/board.py), [B11](source/production/b11-envelope/scene-template.cjs), [B13](source/projects/emu/scene.cjs), [hướng dẫn gốc](source/vendor/SKILL.md) và [phân tích tham chiếu](source/refs). Để chạy, dùng thư mục NetKe đã khôi phục. Thư mục source chỉ phục vụ đọc mã, không chứa kho tệp nhị phân.

[Chỉ dẫn đạo diễn](SYSTEM_PROMPT.md) / [Ghi nhớ](NETKE-MEMORY.md) / [Kiểm thử](TESTED.md) / [Giấy phép DoorlessAI](LICENSE-DoorlessAI)
