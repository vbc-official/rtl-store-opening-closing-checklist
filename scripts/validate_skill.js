#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "211",
  "slug": "rtl-store-opening-closing-checklist",
  "title": "Bộ Checklist mở ca, đóng ca và kiểm quỹ tiền mặt tại cửa hàng bán lẻ",
  "description": "Chuẩn hóa quy trình vận hành hàng ngày tại điểm bán lẻ gồm kiểm tra vệ sinh, thiết bị, trưng bày lúc mở ca, bàn giao giao ca và chốt doanh thu, kiểm đếm quỹ tiền mặt (Z-Report) lúc đóng ca.",
  "category": "Bán lẻ, POS, Kho vận & Chuỗi cung ứng",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin định mức quỹ lẻ",
      "detail": "Số tiền quỹ cố định đầu ca (Float/Change Fund) dùng để thối tiền cho khách tại mỗi quầy thu ngân."
    },
    {
      "field": "Phương thức thanh toán",
      "detail": "Danh sách các hình thức thu tiền tại quầy: Tiền mặt, Quẹt thẻ (POS ngân hàng), Chuyển khoản QR, Ví điện tử, Voucher."
    },
    {
      "field": "Cơ cấu ca làm việc",
      "detail": "Giờ mở cửa, giờ giao ca, giờ đóng cửa và danh sách nhân sự (Cửa hàng trưởng, Thu ngân, Tư vấn viên)."
    },
    {
      "field": "Quy định nộp tiền",
      "detail": "Hạn mức tiền mặt tối đa được giữ tại két và quy trình nộp tiền về ngân hàng/công ty."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Checklist Mở ca (Opening - Trước giờ mở cửa 15-30 phút)",
      "actions": [
        "Mở khóa, kiểm tra an ninh cửa cuốn/camera, bật hệ thống đèn, điều hòa, nhạc nền và khởi động máy tính tiền POS, máy quét, máy in bill.",
        "Kiểm đếm và ký nhận Quỹ tiền lẻ đầu ca (Float); kiểm tra vệ sinh quầy kệ, bảng giá khuyến mãi và bổ sung hàng lên kệ trống."
      ]
    },
    {
      "stepTitle": "Quy trình Giao ca (Shift Handover - Giữa ngày)",
      "actions": [
        "Thu ngân ca trước thực hiện đóng phiên bán hàng trên POS (X-Report), đếm tiền mặt tại ngăn kéo, tổng hợp bill máy quẹt thẻ và QR.",
        "Lập Biên bản giao ca có chữ ký 2 bên (ca giao và ca nhận) xác nhận số tiền mặt bàn giao, quỹ đầu ca và các đơn hàng chờ khách lấy."
      ]
    },
    {
      "stepTitle": "Checklist Đóng ca và Chốt doanh thu (Closing - Z-Report)",
      "actions": [
        "Thực hiện đếm mù tiền mặt theo từng mệnh giá (500k, 200k, ..., 1k) trước khi in báo cáo kết ca Z-Report trên phần mềm POS.",
        "Đối chiếu từng phương thức thanh toán: Tiền mặt thực tế, Tổng bill máy cà thẻ, Tổng giao dịch QR/Ví điện tử khớp với báo cáo Z-Report."
      ]
    },
    {
      "stepTitle": "Xử lý chênh lệch quỹ và niêm phong tiền mặt",
      "actions": [
        "Nếu phát hiện thừa/thiếu tiền: kiểm tra lại các giao dịch hủy đơn, hoàn tiền, nhập nhầm phương thức thanh toán (nhầm Tiền mặt thành Chuyển khoản).",
        "Tách riêng Quỹ lẻ đầu ca ngày hôm sau để lại két an toàn; phần tiền doanh thu niêm phong vào túi có chữ ký xác nhận để nộp ngân hàng/kế toán."
      ]
    },
    {
      "stepTitle": "Kiểm tra an toàn PCCC và khóa cửa hàng",
      "actions": [
        "Tắt các thiết bị điện không cần thiết (đèn trang trí, điều hòa, máy tính), giữ nguyên nguồn cấp cho camera an ninh, tủ đông/tủ mát và server/modem.",
        "Kiểm tra khóa cửa sau, cửa chính, bật hệ thống báo động (nếu có) và gửi báo cáo đóng ca (ảnh chụp Z-Report + bảng kiểm quỹ) lên nhóm quản lý."
      ]
    }
  ],
  "rules": [
    "Công thức kiểm quỹ tiền mặt cuối ca: Tiền mặt phải nộp = Quỹ đầu ca + Doanh thu thu bằng Tiền mặt - Tiền mặt chi trả lại/tạm ứng có phiếu duyệt - Quỹ đầu ca giữ lại cho hôm sau.",
    "Quy tắc Chênh lệch quỹ: Chênh lệch = Tiền thực đếm - Tiền sổ sách POS. Mọi khoản thiếu quỹ không rõ nguyên nhân vượt định mức (ví dụ > 20.000đ) phải lập biên bản giải trình ngay trong ngày.",
    "Nguyên tắc Đếm mù (Blind Close): Thu ngân phải đếm tiền và nhập số lượng từng mệnh giá trước khi hệ thống hiển thị số tiền lý thuyết."
  ],
  "pitfalls": [
    "Gộp chung tiền doanh thu với tiền quỹ lẻ đầu ca không tách bạch khiến ngày hôm sau không có tiền thối hoặc nhầm lẫn số tiền phải nộp.",
    "Không kiểm tra đối chiếu bill máy quẹt thẻ (Settlement) cuối ngày dẫn đến mất tiền do giao dịch báo lỗi hoặc thu ngân bấm nhầm phương thức thanh toán trên POS.",
    "Rút cầu dao tổng khi đóng cửa làm tắt luôn camera an ninh và tủ bảo quản hàng hóa."
  ],
  "checklist": [
    "Bộ Checklist Mở ca - Giao ca - Đóng ca chuẩn cho Cửa hàng trưởng và Thu ngân.",
    "Mẫu Phiếu kiểm đếm quỹ tiền mặt theo mệnh giá và Biên bản bàn giao ca.",
    "Quy trình đối chiếu Z-Report giữa POS, máy quẹt thẻ ngân hàng và chuyển khoản QR.",
    "Checklist kiểm tra an toàn điện, PCCC và an ninh trước khi rời cửa hàng."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
