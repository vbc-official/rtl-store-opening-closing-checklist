#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="211"
SKILL_SLUG="rtl-store-opening-closing-checklist"
REPO_URL="https://github.com/vbc-official/rtl-store-opening-closing-checklist.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin định mức quỹ lẻ" "Số tiền quỹ cố định đầu ca (Float/Change Fund) dùng để thối tiền cho khách tại mỗi quầy thu ngân."
  printf '  - %s: %s\n' "Phương thức thanh toán" "Danh sách các hình thức thu tiền tại quầy: Tiền mặt, Quẹt thẻ (POS ngân hàng), Chuyển khoản QR, Ví điện tử, Voucher."
  printf '  - %s: %s\n' "Cơ cấu ca làm việc" "Giờ mở cửa, giờ giao ca, giờ đóng cửa và danh sách nhân sự (Cửa hàng trưởng, Thu ngân, Tư vấn viên)."
  printf '  - %s: %s\n' "Quy định nộp tiền" "Hạn mức tiền mặt tối đa được giữ tại két và quy trình nộp tiền về ngân hàng/công ty."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bộ Checklist Mở ca - Giao ca - Đóng ca chuẩn cho Cửa hàng trưởng và Thu ngân."
  printf '%s\n' "2. [ ] Mẫu Phiếu kiểm đếm quỹ tiền mặt theo mệnh giá và Biên bản bàn giao ca."
  printf '%s\n' "3. [ ] Quy trình đối chiếu Z-Report giữa POS, máy quẹt thẻ ngân hàng và chuyển khoản QR."
  printf '%s\n' "4. [ ] Checklist kiểm tra an toàn điện, PCCC và an ninh trước khi rời cửa hàng."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
