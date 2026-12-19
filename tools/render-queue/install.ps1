# Registers the two scheduled tasks. Run it again after moving the scripts; it replaces the tasks.
#   Kings render queue    every 5 min: runner.ps1 (no AI)
#   Kings queue check-in  every 1 h:   checkin.ps1 (short headless claude -p)
# Both run as you, only while you are logged on (no stored password), hidden, and on battery too.
$dir = $PSScriptRoot
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 2)
function Add-Task($name, $script, $every) {
    $action = New-ScheduledTaskAction -Execute 'conhost.exe' `
        -Argument "--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File `"$dir\$script`""
    $triggers = @(
        (New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval $every),
        (New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME)
    )
    Register-ScheduledTask -TaskName $name -Action $action -Trigger $triggers -Settings $settings -Force | Out-Null
    "registered: $name (every $every)"
}
Add-Task 'Kings render queue' 'runner.ps1' (New-TimeSpan -Minutes 5)
Add-Task 'Kings queue check-in' 'checkin.ps1' (New-TimeSpan -Hours 1)
