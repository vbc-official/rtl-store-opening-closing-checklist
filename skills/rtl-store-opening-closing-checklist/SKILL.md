---
name: rtl-store-opening-closing-checklist
description: >-
  Kích hoạt khi: Chuỗi cửa hàng hoặc điểm bán lẻ cần đồng bộ chất lượng phục vụ và kỷ luật vận hành giữa các ca làm việc. Chuẩn hóa quy trình vận hành hàng ngày tại điểm bán lẻ gồm kiểm tra vệ sinh, thiết bị, trưng bày lúc mở ca, bàn giao giao ca và chốt doanh thu, kiểm đếm quỹ tiền mặt (Z-Report) lúc đóng ca. Đầu ra: Bộ Checklist Mở ca - Giao ca - Đóng ca chuẩn cho Cửa hàng trưởng và Thu ngân.
---

# Bộ Checklist mở ca, đóng ca và kiểm quỹ tiền mặt tại cửa hàng bán lẻ

> **Nhóm chuyên môn:** Bán lẻ, POS, Kho vận & Chuỗi cung ứng | **Repository:** `vbc-official/rtl-store-opening-closing-checklist`

## 1. Khi nào kích hoạt
- Chuỗi cửa hàng hoặc điểm bán lẻ cần đồng bộ chất lượng phục vụ và kỷ luật vận hành giữa các ca làm việc.
- Thường xuyên xảy ra tình trạng lệch quỹ tiền mặt (thừa/thiếu tiền), mất hóa đơn thanh toán thẻ hoặc quên tắt thiết bị khi đóng cửa.
- Cần bộ công cụ bàn giao ca minh bạch giữa thu ngân ca sáng và ca chiều để quy rõ trách nhiệm.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Kế toán 88/2015/QH13 và chế độ quản lý tiền mặt tại quỹ (Phiếu thu, Phiếu chi, Sổ quỹ tiền mặt, Biên bản kiểm quỹ).
- Quy định về an toàn PCCC, an ninh trật tự tại cơ sở kinh doanh thương mại bán lẻ.
- Chuẩn mực vận hành chuỗi bán lẻ (Retail Store Operations Excellence) về kiểm soát nội bộ tại quầy thu ngân (POS).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin định mức quỹ lẻ** | Số tiền quỹ cố định đầu ca (Float/Change Fund) dùng để thối tiền cho khách tại mỗi quầy thu ngân. |
| **Phương thức thanh toán** | Danh sách các hình thức thu tiền tại quầy: Tiền mặt, Quẹt thẻ (POS ngân hàng), Chuyển khoản QR, Ví điện tử, Voucher. |
| **Cơ cấu ca làm việc** | Giờ mở cửa, giờ giao ca, giờ đóng cửa và danh sách nhân sự (Cửa hàng trưởng, Thu ngân, Tư vấn viên). |
| **Quy định nộp tiền** | Hạn mức tiền mặt tối đa được giữ tại két và quy trình nộp tiền về ngân hàng/công ty. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Checklist Mở ca (Opening - Trước giờ mở cửa 15-30 phút)
  - Mở khóa, kiểm tra an ninh cửa cuốn/camera, bật hệ thống đèn, điều hòa, nhạc nền và khởi động máy tính tiền POS, máy quét, máy in bill.
  - Kiểm đếm và ký nhận Quỹ tiền lẻ đầu ca (Float); kiểm tra vệ sinh quầy kệ, bảng giá khuyến mãi và bổ sung hàng lên kệ trống.

### Bước 2: Quy trình Giao ca (Shift Handover - Giữa ngày)
  - Thu ngân ca trước thực hiện đóng phiên bán hàng trên POS (X-Report), đếm tiền mặt tại ngăn kéo, tổng hợp bill máy quẹt thẻ và QR.
  - Lập Biên bản giao ca có chữ ký 2 bên (ca giao và ca nhận) xác nhận số tiền mặt bàn giao, quỹ đầu ca và các đơn hàng chờ khách lấy.

### Bước 3: Checklist Đóng ca và Chốt doanh thu (Closing - Z-Report)
  - Thực hiện đếm mù tiền mặt theo từng mệnh giá (500k, 200k, ..., 1k) trước khi in báo cáo kết ca Z-Report trên phần mềm POS.
  - Đối chiếu từng phương thức thanh toán: Tiền mặt thực tế, Tổng bill máy cà thẻ, Tổng giao dịch QR/Ví điện tử khớp với báo cáo Z-Report.

### Bước 4: Xử lý chênh lệch quỹ và niêm phong tiền mặt
  - Nếu phát hiện thừa/thiếu tiền: kiểm tra lại các giao dịch hủy đơn, hoàn tiền, nhập nhầm phương thức thanh toán (nhầm Tiền mặt thành Chuyển khoản).
  - Tách riêng Quỹ lẻ đầu ca ngày hôm sau để lại két an toàn; phần tiền doanh thu niêm phong vào túi có chữ ký xác nhận để nộp ngân hàng/kế toán.

### Bước 5: Kiểm tra an toàn PCCC và khóa cửa hàng
  - Tắt các thiết bị điện không cần thiết (đèn trang trí, điều hòa, máy tính), giữ nguyên nguồn cấp cho camera an ninh, tủ đông/tủ mát và server/modem.
  - Kiểm tra khóa cửa sau, cửa chính, bật hệ thống báo động (nếu có) và gửi báo cáo đóng ca (ảnh chụp Z-Report + bảng kiểm quỹ) lên nhóm quản lý.

## 5. Công thức & Quy tắc kiểm soát
- Công thức kiểm quỹ tiền mặt cuối ca: Tiền mặt phải nộp = Quỹ đầu ca + Doanh thu thu bằng Tiền mặt - Tiền mặt chi trả lại/tạm ứng có phiếu duyệt - Quỹ đầu ca giữ lại cho hôm sau.
- Quy tắc Chênh lệch quỹ: Chênh lệch = Tiền thực đếm - Tiền sổ sách POS. Mọi khoản thiếu quỹ không rõ nguyên nhân vượt định mức (ví dụ > 20.000đ) phải lập biên bản giải trình ngay trong ngày.
- Nguyên tắc Đếm mù (Blind Close): Thu ngân phải đếm tiền và nhập số lượng từng mệnh giá trước khi hệ thống hiển thị số tiền lý thuyết.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Gộp chung tiền doanh thu với tiền quỹ lẻ đầu ca không tách bạch khiến ngày hôm sau không có tiền thối hoặc nhầm lẫn số tiền phải nộp.
- [!] Không kiểm tra đối chiếu bill máy quẹt thẻ (Settlement) cuối ngày dẫn đến mất tiền do giao dịch báo lỗi hoặc thu ngân bấm nhầm phương thức thanh toán trên POS.
- [!] Rút cầu dao tổng khi đóng cửa làm tắt luôn camera an ninh và tủ bảo quản hàng hóa.

### Checklist đầu ra bắt buộc
- [ ] Bộ Checklist Mở ca - Giao ca - Đóng ca chuẩn cho Cửa hàng trưởng và Thu ngân.
- [ ] Mẫu Phiếu kiểm đếm quỹ tiền mặt theo mệnh giá và Biên bản bàn giao ca.
- [ ] Quy trình đối chiếu Z-Report giữa POS, máy quẹt thẻ ngân hàng và chuyển khoản QR.
- [ ] Checklist kiểm tra an toàn điện, PCCC và an ninh trước khi rời cửa hàng.
