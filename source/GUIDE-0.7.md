# Nét Kể 0.7
> Bản lưu 0.7. Với bản 0.8, đọc README.md và SYSTEM_PROMPT.md trước. Các thông tin cài đặt cũ chỉ áp dụng cho 0.7.

> Dùng Nét Kể B11 làm video dọc tiếng Việt từ kịch bản sau. Câu cuối nói nhỏ, chừa một nhịp trước khi lật đồng xu. [Dán kịch bản]

Trong workspace đã cài, ChatGPT đọc hướng dẫn cục bộ, chia lời theo ý, chọn chỗ nhấn, so giọng và biên đạo riêng theo bản thu. Không cần người dùng viết mã. Gõ mỗi lệnh trong terminal sẽ không tự sinh ra phần đạo diễn của ChatGPT. Nếu phiên khác không có workspace này, cần đưa gói này vào môi trường có thể chạy mã và yêu cầu đọc SKILL.md.

| Cách gọi | Cách kể | Mẫu thử |
|---|---|---|
| Nét Kể B11 | Mind Games, nhìn nhau, giấu thông tin và lật tình huống | projects/B11/film/final.mp4 |
| Nét Kể B13 | Deadpan History, kể nghiêm túc, đạo cụ tạo tiếng cười | projects/royal/film/final.mp4, chuyện cung đình hư cấu |
| Nét Kể B6 | Studio 62, tình huống đời thường và tương tác đồ vật | projects/B6/film/preview.mp4 |

## Một dự án mới

Ví dụ dưới đây dùng thư mục chưa tồn tại và tệp story.txt chứa lời đọc. Các thao tác biên tập giữa lệnh do ChatGPT thực hiện theo SKILL.md.

```sh
./netke doctor --style B11
./netke init projects/new --style B11 --script story.txt
# Duyệt phân câu, sửa accent, rate, intent, pause, lines và fx trong direction.json
./netke voice projects/new
# So rank.json, context.json, direction.suggested.json, nghe các take. Chốt direction.json
./netke clock projects/new
# Biên đạo theo cues, duyệt toàn bộ mã cảnh mới trước khi xác nhận mã băm
sha256sum projects/new/film/scene.cjs
./netke render projects/new --reviewed-sha256 HASH
./netke qc projects/new
```

B6 dùng shots.json và thêm --beats với các giây cần kiểm tra, phân cách bằng dấu phẩy. Sau khi xem bản có tiếng, tuân theo vendor/references/b6-studio.md để duyệt bản cụ thể trước khi xuất 1080. Tiến trình giữ nguyên video cũ, mỗi lần thay đổi hãy tạo bản mới. Các phim trong gói là thử nghiệm nội bộ.

## Phần giọng

VieNeu v3 Turbo ONNX chạy CPU, ba lượt mỗi câu cho mỗi giọng đã chọn. Whisper small kiểm lời. Chấm sơ bộ bằng độ khớp chữ, tốc độ, năng lượng, độ biến thiên cao độ và mức nhấn đo được. Phần context ghép nhiều phương án theo nhóm câu, kiểm lại cả đoạn và lưu gợi ý riêng. Không ép tốc độ WAV. Các trường cảm xúc giúp người đạo diễn chọn cách đọc, không điều khiển trực tiếp ngữ điệu mô hình. Không sao chép danh tính giọng. Mốc chính dựa trên độ dài thực của WAV. Cần so trực tiếp với tai nghe khi ngắt phụ đề trong một câu.

## Cài trên máy Linux khác

Cần Node 20 trở lên, npm, Python 3.11 trở lên, uv, curl, make, FFmpeg có libx264 và AAC, ffprobe, trình điều khiển đồ họa phù hợp với wgpu cho B6. Chạy từ thư mục đã giải nén. Lần đầu cần mạng để lấy gói và trọng số. Không kèm mô hình, môi trường ảo hay tám tệp nghe nhìn dùng làm mẫu của Studio 62. SVD_SOURCE trỏ tới thư mục bộ gốc có assets/b6/studio đã được phép sử dụng trên máy. Thiếu mẫu thì cài B11 và B13, báo mã 2 và giữ khóa B6. Xem restore.py.

```sh
SVD_SOURCE=/path/to/directing-stickman-videos bash install.sh
make doctor
make test
make listen
```

make test đối chiếu ba phim có sẵn, mã băm, âm thanh, thời lượng, phụ đề và các tình huống từ chối. make listen chạy lại nhận dạng và đo trên MP4. Kết quả kiểm tra máy trong TEST.log và film/qc.json. drift_ms đo chênh thời lượng hai luồng. low_change_seconds đánh dấu mẫu hình thay đổi ít ở 4 lần lấy mẫu mỗi giây, kể cả khoảng dừng có chủ ý. Không dùng số bài test để chấm diễn xuất.

## Nguồn và giới hạn

Bản chọn lọc từ https://github.com/doorlessai/stickman-video-director tại a2c66da7f8865c0f1463d2f465c48581a0039683, giấy phép MIT trong LICENSE-DoorlessAI. Giữ bộ vẽ gốc, sửa chọn phông Noto Sans trong b-finish.py cho dấu tiếng Việt. Các ghi chú tham chiếu đã phân tích ở refs gồm S1–S7, giọng Việt và chuyển động B6. Đạo cụ, bố cục và hành động mới được dựng bằng API gốc. B6 dùng lại bối cảnh trao ô của dự án cũ. Không phân phối lại kho video tham chiếu hoặc nhạc bên ngoài.

LOCK.json phát hiện sai lệch khi chạy, kiểm tra tệp cảnh và đối chiếu mã băm sau khi đọc mã. Chỉ thực thi mã do tác giả tin cậy đã xem xét. Đây không phải môi trường cách ly bảo mật. Các mẫu vẫn cần người xem đánh giá nghệ thuật và giọng. Không tự nhận người dùng đã duyệt hay tự đăng phim.
