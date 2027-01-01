# HƯỚNG DẪN PHONG CÁCH NÉT KỂ B13 – DEADPAN HISTORY & MASTER PROMPT ĐIỀU HƯỚNG

## 1. QUY TẮC TRIỂN KHAI BẮT BUỘC (EXECUTION MANDATE)

- **Tính chất tài liệu:** Toàn bộ thông số hình ảnh, giọng đọc và phân cảnh trong bộ tài liệu này là **chuẩn tham chiếu định hướng**. Hệ thống (ChatGPT / công cụ dựng video stickman) cần **tự chủ tinh chỉnh** cấu trúc shot, cách chia nhịp, thiết kế asset và tham số kỹ thuật sao cho phù hợp nhất với năng lực thực tế của tool hiện có.
- **Yêu cầu đầu ra duy nhất:** Triển khai trọn vẹn **01 VIDEO HOÀN CHỈNH (đủ 3–5 phút, từ giây 0:00 đến kết thúc)** với đầy đủ giọng đọc, hoạt hình stickman, chuyển cảnh, nhạc nền và SFX.
- **CẤM LÀM ĐOẠN NHÁP XIN DUYỆT:** Tuyệt đối **KHÔNG** dựng trước 1 cảnh mẫu, 1 đoạn 15–30 giây hay 1 bản preview rồi dừng lại hỏi người dùng duyệt. Hệ thống phải tự kiểm duyệt nội bộ theo Checklist QC ở Mục 4, tự sửa lỗi nếu có, và bàn giao thẳng **01 video hoàn chỉnh cuối cùng**.

---

## 2. ĐẶC TRƯNG CỐT LÕI PHONG CÁCH B13 – DEADPAN HISTORY

Phong cách **B13 – Deadpan History** tạo sức hút bằng sự **đối lập có chủ đích**: câu chuyện lịch sử càng phi lý, hỗn loạn bao nhiêu thì giọng kể và cách trình bày ban đầu lại càng tỉnh bơ, nghiêm túc bấy nhiêu — rồi bất ngờ cắt nhịp sang khoảng lặng hoặc câu chốt mỉa mai khô khốc.

| Trụ cột | Tiêu chuẩn bắt buộc cho B13 – Deadpan History | Lỗi cần loại bỏ tuyệt đối |
| :--- | :--- | :--- |
| **Biên kịch & Nhịp điệu** | Mở đầu gây sốc trong 3 giây đầu. Cấu trúc leo thang phi lý (bối cảnh nghiêm túc → quyết định sai lầm → sự cố dở khóc dở cười → kết cục mỉa mai). Không kéo dài lê thê. | Mở đầu rườm rà kiểu giáo khoa; giải thích lại câu đùa; thừa câu nối sáo rỗng. |
| **Đạo diễn giọng đọc** | Giọng nền tỉnh bơ, rõ chữ, hơi lạnh và châm biếm ngầm. Biết đổi tông rõ rệt khi vào `[CÁCH KỂ: TRANG TRỌNG GIẢ VỜ]`, `[CÁCH KỂ: ĐỐI THOẠI]` và `[CÁCH KỂ: HẠ GIỌNG, KHÔ KHỐC]`. Tôn trọng tuyệt đối dấu `,` và `[NGẮT LẶNG]`. | Đọc đều đều một tông từ đầu đến cuối; lên giọng lố kiểu quảng cáo; đọc dính chữ bỏ qua dấu `,`. |
| **Hoạt hình & Diễn xuất** | Nhân vật stickman có trọng lượng, quán tính, tương tác đồ vật thật (vác súng, đập súng, xe xóc nảy, ngã lộn nhào). Biểu cảm khuôn mặt đổi tức thì theo cao trào (tự tin → hoang mang → bất lực). Cảnh đối thoại có cử chỉ tay và hướng nhìn (eye-line) qua lại. | Ảnh tĩnh zoom ra vào (Ken Burns effect); nhân vật trượt cứng không có bước chân; đứng im không đổi biểu cảm suốt 5–10 giây. |
| **Đạo diễn hình ảnh** | Kết hợp linh hoạt giữa **bản đồ/sơ đồ Whiteboard** (giải thích bối cảnh, số liệu) với **cảnh diễn xuất Stickman** (hành động, đối thoại). Đổi cỡ cảnh liên tục: Toàn cảnh (establishing) → Trung cảnh (hành động) → Cận cảnh (biểu cảm chết lặng). | Giữ nguyên 1 góc máy phẳng suốt cả phân cảnh; nền quá rối làm chìm nét vẽ stickman. |
| **Thiết kế âm thanh** | Nhạc nền tiết chế, phục vụ sự tương phản (nhạc hành quân hào hùng → cắt bụp về im lặng tuyệt đối khi gặp sự cố). Foley và SFX khớp đúng khung hình (tiếng kẹt đạn, bước chân chim, gỗ gãy, đồng xu rơi). | Nhạc nền quá to lấn giọng đọc; thiếu khoảng lặng trước punchline; SFX lệch nhịp hình ảnh. |

---

## 3. BẢNG ÁNH XẠ CHỈ ĐẠO GIỌNG ĐỌC & DIỄN XUẤT CHO AI / TOOL

### 3.1. Ánh xạ thẻ `[CÁCH KỂ]` sang thông số Voice Direction / TTS

| Thẻ trong kịch bản | Tốc độ đọc | Cao độ & Âm lượng | Kỹ thuật ngắt nghỉ & Nhấn nhá |
| :--- | :--- | :--- | :--- |
| `TỈNH BƠ, NGHIÊM TÚC` | 1.0x (chuẩn, đều) | Trung bình, vững giọng | Ngắt gọn 0.25s ở mỗi dấu `,`, giữ vẻ khách quan như phát thanh viên. |
| `HẠ GIỌNG, KHÔ KHỐC, CHÂM BIẾM` | 0.9x (chậm nhẹ) | Hạ thấp 5–10%, khô, gọn | Bắt buộc có `[NGẮT LẶNG 0.6–0.8s]` ngay trước câu chốt; hạ âm ở chữ cuối câu. |
| `TĂNG TỐC NHẸ / NHANH, DỒN DẬP` | 1.1x – 1.15x | Nâng nhẹ năng lượng | Ngắt dấu `,` dứt khoát, tạo cảm giác sự việc dồn dập mất kiểm soát. |
| `TRANG TRỌNG GIẢ VỜ` | 0.95x | Trầm, hơi kịch tính | Tạo cảm giác phim chiến tranh hào hùng để chuẩn bị cú bẻ lái hài hước phía sau. |
| `ĐỐI THOẠI — NÔNG DÂN` | 1.1x (gấp gáp) | Cao hơn giọng kể nhẹ | Giọng sốt ruột, khẩn thiết, phân biệt rõ với giọng người kể. |
| `ĐỐI THOẠI — BỘ TRƯỞNG` | 0.95x (khoan thai) | Trầm, tự đắc | Nhấn vào các cụm từ khoe khoang ("rất tốt", "oai phong"). |

### 3.2. Các điểm kiểm tra diễn xuất bắt buộc trong kịch bản

1. **Cảnh 1 (Hook):** Nhịp cắt từ dáng lính oai vệ sang con đà điểu chớp mắt phải khớp tuyệt đối với điểm tắt nhạc nền.
2. **Cảnh 2 (Whiteboard → Stickman):** Chuyển mượt từ đồ họa bản đồ vẽ nét sang cảnh nhân vật nông dân đánh rơi cuốc.
3. **Cảnh 3 (Đối thoại 2 nhân vật):** Hai stickman đứng đối diện, người nói có chuyển động tay và đầu, người nghe có phản ứng ánh mắt/tư thế.
4. **Cảnh 4 (Kẹt đạn):** Khoảnh khắc bóp cò mà súng chỉ kêu *cạch... cạch* phải đi kèm khoảng lặng tuyệt đối (không nhạc nền) và chuyển động tay đập vào thân súng.
5. **Cảnh 5 (Xe tải truy đuổi):** Thể hiện rõ độ xóc nảy vật lý của xe và xạ thủ, cú đâm hàng rào có quán tính hất văng nhân vật.
6. **Cảnh 6 (Thống kê & Chốt kết):** Số liệu `9.860 viên đạn` vs `986 con đà điểu` hiển thị trực quan trên bảng trắng, câu cuối thả nhẹ rồi chốt bằng tiếng đồng xu *keng*.

---

## 4. CHECKLIST TỰ KIỂM DUYỆT (QUALITY CONTROL) TRƯỚC KHI XUẤT VIDEO

Trước khi bàn giao video hoàn chỉnh, hệ thống phải tự rà soát 6 hạng mục sau và **tự dựng lại các đoạn không đạt**:

- [ ] **Không cảnh chết:** Không có shot nào đứng yên hoặc chỉ zoom ảnh tĩnh quá 3 giây mà thiếu chuyển động nhân vật/đồ họa.
- [ ] **Nhất quán nhân vật:** Trang phục/phụ kiện phân biệt nhân vật (mũ lính rộng vành của Thiếu tá Meredith, mũ nông dân, cà vạt Bộ trưởng, dáng đà điểu) đồng nhất xuyên suốt từ Cảnh 1 đến Cảnh 6.
- [ ] **Đúng nhịp dấu phẩy & khoảng lặng:** Giọng đọc không đọc lướt qua dấu `,`, các mốc `[NGẮT LẶNG]` được giữ sạch nhạc nền và đủ thời lượng.
- [ ] **Phân tách giọng rõ:** Chuyển từ lời người kể sang lời thoại Nông dân và Bộ trưởng ở Cảnh 3 nghe ra ngay sự khác biệt về sắc thái.
- [ ] **Đồng bộ SFX:** Tiếng súng nổ, tiếng *cạch cạch* kẹt đạn, tiếng va chạm *RẦM* và tiếng đồng xu *keng* khớp chính xác khung hình.
- [ ] **Trọn vẹn đầu – đuôi:** Video hoàn chỉnh đủ cả 6 cảnh (3–5 phút), có mở đầu hook và câu chốt kết gọn, không bị cắt cụt giữa chừng.

---

## 5. MASTER PROMPT ĐIỀU HƯỚNG (DÁN TRỰC TIẾP VÀO CHATGPT / TOOL VIDEO)

```text
BẠN LÀ ĐẠO DIỄN VÀ HỆ THỐNG SẢN XUẤT VIDEO HOẠT HÌNH STICKMAN CHUYÊN NGHIỆP (PHONG CÁCH: NÉT KỂ B13 – DEADPAN HISTORY).

Tôi đính kèm 2 tài liệu tham chiếu:
1. File kịch bản hoàn chỉnh: 01_kich_ban_b13_cuoc_chien_da_dieu_1932.md
2. File hướng dẫn phong cách & tiêu chuẩn kỹ thuật: 02_phong_cach_b13_va_prompt_dieu_huong.md

YÊU CẦU THỰC THI BẮT BUỘC:
1. Coi 2 file trên là chuẩn tham chiếu kỹ thuật. Bạn hãy tự phân tích năng lực thực tế của pipeline/tool hiện tại và chủ động tinh chỉnh chi tiết storyboard, chuyển động stickman, góc máy, nhịp cắt và tham số âm thanh để đạt chất lượng cao nhất mà tool làm được.
2. TRIỂN KHAI TRỌN VẸN 01 VIDEO HOÀN CHỈNH (đủ 6 cảnh, thời lượng 3–5 phút) từ đầu đến cuối.
3. TUYỆT ĐỐI KHÔNG làm trước 1 đoạn nháp/demo ngắn để xin tôi duyệt. Không dừng lại hỏi xác nhận giữa chừng. Tự chạy quy trình biên kịch hình ảnh -> chỉ đạo giọng đọc (đọc đúng dấu phẩy, đúng thẻ [CÁCH KỂ] và [NGẮT LẶNG], KHÔNG đọc các thẻ chú thích thành tiếng) -> dựng animation stickman có chuyển động thật (chống lỗi ảnh tĩnh zoom) -> phối nhạc nền & SFX khớp khung hình -> tự kiểm duyệt theo Checklist QC và tự sửa các cảnh lỗi -> xuất thẳng 01 file video hoàn chỉnh cuối cùng.
4. Ưu tiên cao nhất cho 3 yếu tố: (a) nhịp kể deadpan châm biếm tự nhiên có khoảng lặng trước câu chốt, (b) chuyển động vật lý & biểu cảm stickman rõ ràng không bị cứng, (c) âm thanh/SFX đồng bộ chặt với hành động và tắt nhạc đúng lúc.

Bắt đầu triển khai hoàn thiện toàn bộ video ngay bây giờ.
```
