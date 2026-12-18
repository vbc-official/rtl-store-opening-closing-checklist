<#
.SYNOPSIS
PowerShell runner for standalone skill repository rtl-store-opening-closing-checklist.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/rtl-store-opening-closing-checklist'
)

$ErrorActionPreference = 'Stop'
$SkillId = '211'
$SkillSlug = 'rtl-store-opening-closing-checklist'
$RepoUrl = 'https://github.com/vbc-official/rtl-store-opening-closing-checklist.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin định mức quỹ lẻ'; Detail = 'Số tiền quỹ cố định đầu ca (Float/Change Fund) dùng để thối tiền cho khách tại mỗi quầy thu ngân.' },
    @{ Field = 'Phương thức thanh toán'; Detail = 'Danh sách các hình thức thu tiền tại quầy: Tiền mặt, Quẹt thẻ (POS ngân hàng), Chuyển khoản QR, Ví điện tử, Voucher.' },
    @{ Field = 'Cơ cấu ca làm việc'; Detail = 'Giờ mở cửa, giờ giao ca, giờ đóng cửa và danh sách nhân sự (Cửa hàng trưởng, Thu ngân, Tư vấn viên).' },
    @{ Field = 'Quy định nộp tiền'; Detail = 'Hạn mức tiền mặt tối đa được giữ tại két và quy trình nộp tiền về ngân hàng/công ty.' }
)
$Checklist = @(
    'Bộ Checklist Mở ca - Giao ca - Đóng ca chuẩn cho Cửa hàng trưởng và Thu ngân.',
    'Mẫu Phiếu kiểm đếm quỹ tiền mặt theo mệnh giá và Biên bản bàn giao ca.',
    'Quy trình đối chiếu Z-Report giữa POS, máy quẹt thẻ ngân hàng và chuyển khoản QR.',
    'Checklist kiểm tra an toàn điện, PCCC và an ninh trước khi rời cửa hàng.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Bộ Checklist mở ca, đóng ca và kiểm quỹ tiền mặt tại cửa hàng bán lẻ'
            Category = 'Bán lẻ, POS, Kho vận & Chuỗi cung ứng'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
