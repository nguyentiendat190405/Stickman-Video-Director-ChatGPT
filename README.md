# Nét Kể 0.8

Ba phim hoạt hình tiếng Việt, ba cách kể chuyện. Dự án phát triển từ [Stickman Video Director của DoorlessAI](https://github.com/doorlessai/stickman-video-director) với giọng Việt, biên đạo theo nhịp thoại và kiểm tra đồng bộ.

| B6 Studio 62 | B11 Mind Games | B13 Deadpan History |
|---|---|---|
| [![Nam và Khang](docs/B6.gif)](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/#b6) | [![Chiếc phong bì trống](docs/B11.gif)](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/#b11) | [![Đà điểu](docs/B13.gif)](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/#b13) |
| [Chiến dịch dọn phòng trong 15 phút](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/#b6) | [Chiếc phong bì trống](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/#b11) | [Cuộc chiến đà điểu 1932](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/#b13) |
| 03:45,5 | 03:42 | 03:48,5 |

Chọn hình hoặc tên phim để xem bản có tiếng trên GitHub Pages. Tải phim HD riêng bên dưới.

[B6 MP4 720p](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/releases/download/v0.8.0/B6.mp4) &nbsp; [B11 MP4 1080p](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/releases/download/v0.8.0/B11.mp4) &nbsp; [B13 MP4 720p](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/releases/download/v0.8.0/B13.mp4)

**[Xem cả ba phim](https://nguyentiendat190405.github.io/Stickman-Video-Director-ChatGPT/)** &nbsp; [Tải Nét Kể 0.8 đầy đủ](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/releases/download/v0.8.0/NetKe-0.8.zip)

## Dùng trên ChatGPT

Cách nhanh nhất là tải **[NetKe-0.8.zip](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/releases/download/v0.8.0/NetKe-0.8.zip)** từ bản phát hành, giải nén và mở thư mục NetKe. Không cần chạy unpack.py với tệp này.

Nếu tải [ZIP của repo](https://github.com/nguyentiendat190405/Stickman-Video-Director-ChatGPT/archive/refs/heads/main.zip), hãy giải nén rồi chạy `python3 unpack.py` trong thư mục vừa giải nén. Lệnh ghép 27 phần, kiểm tra SHA-256 và khôi phục thư mục **NetKe**. Mở **NetKe/index.html** để xem phim, hoặc đọc [hướng dẫn cài và chạy](HOWTO.md). Có thể giao cả bước giải nén cho ChatGPT trong môi trường có chạy mã và cài được phụ thuộc.

> Giải nén và khôi phục Nét Kể. Đọc SYSTEM_PROMPT.md, SKILL.md, NETKE-MEMORY.md trong thư mục NetKe. Kiểm tra bộ dựng, dùng Nét Kể B6 làm video 16:9 có giọng tiếng Việt theo kịch bản bên dưới. Giữ nguyên cách vẽ của bộ gốc, đạo diễn cảnh mới theo lời thoại, kiểm tra hình tiếng trước khi xuất MP4 và SRT.

Thay B6 bằng B11 hoặc B13 để đổi phong cách. Chất lượng phụ thuộc kịch bản, cách chọn giọng và biên đạo. Tài khoản mới cần môi trường cài được các thư viện và trọng số giọng.

## Xem mã nguồn

[Phần mã để đọc trên GitHub](source) gồm [B6](source/projects/clean/board.py), [B11](source/production/b11-envelope/scene-template.cjs), [B13](source/projects/emu/scene.cjs), [hướng dẫn gốc](source/vendor/SKILL.md) và [phân tích tham chiếu](source/refs). Để chạy, dùng thư mục NetKe đã khôi phục. Thư mục source chỉ phục vụ đọc mã, không chứa kho tệp nhị phân.

[Chỉ dẫn đạo diễn](SYSTEM_PROMPT.md) / [Ghi nhớ](NETKE-MEMORY.md) / [Kiểm thử](TESTED.md) / [Giấy phép DoorlessAI](LICENSE-DoorlessAI)
