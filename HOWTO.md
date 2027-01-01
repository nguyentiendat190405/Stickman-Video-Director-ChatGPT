# Nét Kể 0.8

Hoạt hình kể chuyện tiếng Việt với ba bộ dựng gốc của [DoorlessAI](https://github.com/doorlessai/stickman-video-director). Mỗi phim có kịch bản, bản thu từng câu, dữ liệu thời gian, mã dựng cảnh và bản MP4.

| B6 Studio 62 | B11 Mind Games | B13 Deadpan History |
|---|---|---|
| [![Dọn phòng](docs/B6.gif)](videos/B6.mp4?raw=true) | [![Phong bì](docs/B11.gif)](videos/B11.mp4?raw=true) | [![Đà điểu](docs/B13.gif)](videos/B13.mp4?raw=true) |
| [Chiến dịch dọn phòng trong 15 phút](videos/B6.mp4?raw=true) | [Chiếc phong bì trống](videos/B11.mp4?raw=true) | [Cuộc chiến đà điểu 1932](videos/B13.mp4?raw=true) |
| 03:45,5 — 720p | 03:42 — 1080p | 03:48,5 — 720p |

Các ảnh trên là trích đoạn chuyển động. Bấm tên phim để mở tệp MP4. Muốn dùng trình phát có tiếng và thanh tua, mở [index.html](index.html) sau khi giải nén. Có thể phục vụ thư mục này bằng GitHub Pages. B13 là bản nén từ phim đã duyệt, giữ bản dựng và âm thanh.

## Đưa sang ChatGPT khác

Tải ZIP, đưa vào một phiên có khả năng chạy mã, cài gói và truy cập mạng khi thiết lập lần đầu. Sao chép yêu cầu sau rồi dán kịch bản vào cuối.

> Giải nén Nét Kể. Đọc AGENTS.md, SYSTEM_PROMPT.md, SKILL.md và NETKE-MEMORY.md. Kiểm tra môi trường, chạy kiểm thử trong README. Dùng Nét Kể B6, ngang 16:9, làm phim tiếng Việt theo kịch bản bên dưới. Dùng đúng bộ vẽ gốc. Nghe giọng từng vai trước khi chia cảnh. Tạo cảnh mới theo thời lượng WAV, kiểm tiếp xúc, phụ đề và âm thanh. Trả MP4 hoàn chỉnh cùng tệp SRT. Nếu thiếu thành phần, báo đúng tên và giữ nguyên bộ vẽ.

Thay B6 bằng B11 hoặc B13 tùy phim. Lệnh gọi chỉ có hiệu lực khi phiên mới đã đọc gói. ChatGPT đảm nhiệm biên tập và biên đạo. Bộ dựng không thể tự suy ra mọi chuyển động chỉ từ một đoạn văn.

## Cài và kiểm tra

Khuyến nghị Linux x86-64, Python 3.12, uv, Node.js 22 hoặc 24, npm, FFmpeg có libass và libx264, ffprobe, curl, fontconfig và trình điều khiển đồ họa cho WebGPU. B6 đã chạy bằng Mesa llvmpipe OpenGL trên CPU. Cần đủ dung lượng ghi video trung gian. Không tải tệp .env hoặc khóa truy cập lên repo.

```bash
python3 verify.py
./netke doctor
bash install.sh
make test
```

Lần đầu cài đặt cần truy cập npm, kho Python, GitHub và Hugging Face. Phiên chỉ có chat văn bản hoặc máy chặn cài gói không chạy được toàn bộ luồng. Trọng số VieNeu và Whisper được tải riêng, đối chiếu SHA-256 trong studio. Chương trình không cần API trả phí để đọc tiếng Việt. Phiên khác có thể cho giọng và diễn xuất khác. Để tái dựng phim đã chốt hãy dùng các WAV đã lưu.

## Phim mới

Tạo loi.txt chỉ gồm lời đọc. Chọn thư mục mới cho mỗi lần làm. Với một người kể có thể bắt đầu như sau.

```bash
./netke init projects/moi --style B6 --script loi.txt
# Biên tập story.json và direction.json, sau đó thu và chọn lượt đọc
./netke voice projects/moi
./netke context projects/moi
./netke clock projects/moi --ratio 16:9
```

Theo [hướng dẫn đạo diễn](SYSTEM_PROMPT.md), dùng mốc đã đo để viết shots.json (B6) hay scene.cjs (B11 và B13). Đọc mã trước khi chạy. Tính SHA-256 của cảnh đã xem xét, rồi dùng ./netke render projects/moi --reviewed-sha256 HASH. B6 cần thêm --beats với các giây tiếp xúc, ví dụ 0.3,1.2,2.4 khi nằm trong thời lượng. Kết thúc bằng ./netke qc projects/moi. Phim nhiều vai dùng các dự án dài bên dưới làm mẫu chia nhóm giọng.

## Tái dựng ba phim mẫu

Chạy trong bản sao sạch sau khi cài đặt. Các lệnh có thể tốn nhiều thời gian. Tệp trong videos được giữ nguyên.

| Lệnh | Nguồn chính | Đầu ra |
|---|---|---|
| bash replay.sh B6 | [Diễn xuất](projects/clean/board.py), [âm thanh](projects/clean/mix.py) | projects/clean/final.mp4 |
| bash replay.sh B11 | [Bàn giao của Dot](production/b11-envelope/PRODUCTION.md), sáu cảnh trong film | Chiec-phong-bi-trong-NET-KE-B11.mp4 |
| bash replay.sh B13 | [Mã cảnh](projects/emu/scene.cjs), [âm thanh](projects/emu/mix.py) | projects/emu/final.mp4 |

B6 dùng Stage, Plan.frame và Screen của Studio 62. Hình gốc 896 × 504, giữ mỗi hình 2 hoặc 3 khung tùy chuyển động, ghép phụ đề ở 1280 × 720, xuất 30 fps. Người kể dùng Thiện Minh, Nam dùng Hải Đăng, Khang dùng Thái Sơn, mẹ dùng Mai Anh. Khẩu hình mô phỏng theo biên độ. Chuyển động bát được biên đạo theo sáu mốc tiếp xúc. Các khung hình mẫu cũ ở projects/B6, projects/B11 và projects/royal phục vụ kiểm thử hồi quy.

## Nguồn và phạm vi

- [Kịch bản](briefs), [ghi nhớ](NETKE-MEMORY.md), [phân tích tham chiếu](refs), [hướng dẫn kỹ thuật](vendor/references), [quy trình](SKILL.md) và [sơ đồ lõi 0.7](production/So-do-Net-Ke-0.7.svg).
- Bộ gốc DoorlessAI tại a2c66da7f8865c0f1463d2f465c48581a0039683, xem [giấy phép](LICENSE-DoorlessAI). Giữ bộ vẽ và tài sản theo LOCK.json, dùng Noto Sans hỗ trợ dấu tiếng Việt. Hiệu ứng được chọn từ thư viện gốc, xem [ghi công](production/CREDITS.md) và production/licenses. Nhạc mới và thoại dựng phim nằm trong production và thư mục từng phim.
- Gói giữ tham chiếu hình, các phân tích, mốc và phim do dự án tạo. Không đăng lại kho video, giọng mẫu hoặc nhạc bên ngoài chưa có quyền phân phối. Tám tệp minh họa B6 của bản gốc được liệt kê trong EXTERNAL.json. Nếu có bản hợp lệ, chạy SVD_SOURCE=/duong/dan/directing-stickman-videos python3 restore.py. Bộ di động dựng phim mới bằng chính Studio 62 và hoạt động không cần tám tệp này. Các bước xác nhận đối chiếu kho gốc cần khôi phục đủ tệp.
- Không kèm tài khoản, khóa, thư mục máy ảo hay lời nhắc nội bộ của dịch vụ. SYSTEM_PROMPT.md là chỉ dẫn riêng do dự án cung cấp.

