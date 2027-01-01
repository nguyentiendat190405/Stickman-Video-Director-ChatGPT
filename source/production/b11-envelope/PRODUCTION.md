# Chiếc phong bì trống — Nét Kể B11

- Dựng từ Nét Kể 0.7 (bản người dùng duyệt B13), sử dụng B11 Mind Games gốc của DoorlessAI. Không thay bộ vẽ, nhân vật, rig, bộ hiệu ứng hoặc file LOCK.
- Đọc kịch bản sáu cảnh, tách các câu thoại theo mục tiêu diễn xuất và nhịp. Phong cách kể noir, chuyển từ điềm tĩnh → thách thức → lộ chi tiết → dồn dập → lật bài.
- Dùng Hải Đăng (người dẫn), Quốc Tuấn (Minh), Phạm Tuyên (Hưng). M/H chọn sau khi thử thêm Thanh Bình và Thiện Minh. Cùng một voice preset trong từng vai; không clone người thật.
- Ba lượt đọc mỗi câu với nhiệt độ .58/.74/.88. So sánh ASR, tốc độ, năng lượng; chọn ngữ điệu dựa vào bản thu thật và yêu cầu lời. ASR có lỗi về dấu và một số từ; không coi ASR là người nghe.
- 66 đơn vị lời, khoảng nghỉ theo tình huống (không đọc thẻ chỉ đạo thành tiếng); cue theo thời lượng WAV đo được. Miệng hai nhân vật điều khiển bằng biên độ WAV thực, không khẳng định phoneme/lip-sync chuyên nghiệp.
- B11 16:9 native renderer. Nhiều shot đối diện, cận tay, cận đồng hồ, nhìn qua vai bằng diễn viên native rear:true, blueprint, phản ứng, lời thoại và bằng chứng.
- Thiết kế âm thanh gốc: B11 native foley + tiếng đồng hồ, phòng, giấy, ghế, nhịp căng thẳng và ba nốt kết phim tổng hợp tại máy. Không dùng nhạc/giọng người khác.
- Kỹ thuật: dùng native autopilot check, render, verify từng đoạn; kiểm tra lại final encode và phụ đề. Kết quả benchmark kỹ thuật và giới hạn trong film/delivery-qa.json.

## Khôi phục dự án
Bản 0.8 đã có toàn bộ thư mục dự án. Dùng bash replay.sh B11 từ thư mục gốc. Tất cả scene được author từ dữ liệu cue và API gốc. Giữ nguyên footage và voice đã duyệt; chỉ render cảnh cần sửa. Native code phải được kiểm tra trước khi chạy.

- dialogue.tsv và dialogue.json: kịch bản/đạo diễn câu thoại.
- voice-comparison.json: đánh giá ASR, chọn giọng theo vai; từng nhóm N, M, H, M2, H2, Npatch có nguồn WAV và metadata.
- scene-template.cjs: đạo diễn hình; assemble.py: phân phối cue, subtitle và dữ liệu âm lượng.
- film/part1..6: file request, cues, effects, scene, voice, proof; actual native video đã được xác minh.
- score.py và complete.sh: mix cuối/do PI audio original, nối các phân đoạn native.
