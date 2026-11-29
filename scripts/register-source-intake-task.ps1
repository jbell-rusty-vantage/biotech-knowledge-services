# Registers (or updates) the daily Windows scheduled task for source intake. Runs as the current user while logged
# on (no stored password), daily at 05:30 local, catching up after a missed start; one instance at a time; 6 h cap.
# Remove with: Unregister-ScheduledTask -TaskName "BellLabs Source Intake (daily)" -Confirm:$false
param([string]$At = "05:30")
$script = Join-Path $PSScriptRoot "source-intake-due.ps1"
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$script`""
$trigger = New-ScheduledTaskTrigger -Daily -At $At
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 6) -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName "BellLabs Source Intake (daily)" -Description "biotech-knowledge-services: bks-intake set due (source sets), then upload. Logs: runs/source-intake/schedule." -Action $action -Trigger $trigger -Settings $settings -Principal $principal -Force | Out-Null
Get-ScheduledTask -TaskName "BellLabs Source Intake (daily)" | Get-ScheduledTaskInfo | Select-Object TaskName, NextRunTime, LastRunTime, LastTaskResult
