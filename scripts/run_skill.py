#!/usr/bin/env python3
"""Python runner and input validator for rtl-store-opening-closing-checklist."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
