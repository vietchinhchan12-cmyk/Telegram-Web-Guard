# Read-only local check. Do not elevate or change execution policy.
$ErrorActionPreference = 'Stop'
function Show-Check([string]$Label, [scriptblock]$Query) {
  try {
    $result = & $Query
    if ($null -eq $result) { throw 'missing' }
    if ($result -eq $true) { $state = 'ON' } else { $state = 'REVIEW' }
  } catch { $state = 'UNKNOWN' }
  Write-Host "$Label  $state"
}
Show-Check 'Defender real-time protection' { (Get-MpComputerStatus).RealTimeProtectionEnabled }
Show-Check 'Defender signatures within 2 days' { (Get-MpComputerStatus).AntivirusSignatureAge -in @(0,1,2) }
Show-Check 'Defender tamper protection' { (Get-MpComputerStatus).IsTamperProtected }
foreach ($profile in 'Domain','Private','Public') {
  Show-Check "Firewall $profile" {
    (Get-NetFirewallProfile -PolicyStore ActiveStore -Name $profile).Enabled.ToString() -eq 'True'
  }
}
Write-Host 'REVIEW or UNKNOWN: check Windows Security, including any third-party antivirus.'
Write-Host 'This does not check Telegram sessions, passcodes or browser extensions.'
Read-Host 'Press Enter to close' | Out-Null
