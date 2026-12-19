# Cheap Claude check-in for the render queue. Task Scheduler runs it every 3 hours (install.ps1).
# Calls `claude -p` only when it can do something useful, and never near the weekly usage limit.
param(
    [string]$Repo = 'C:\Users\baerc\KingsData\wt-render-queue',
    [string]$Q = 'C:\Users\baerc\KingsData\render-queue',
    [string]$Model = 'sonnet',
    [double]$WeeklyStop = 0.85   # skip while the last seen 7-day usage is at or above this share
)
$ErrorActionPreference = 'Continue'   # git writes progress to stderr
$OutputEncoding = [Text.Encoding]::UTF8   # the prompt goes to claude through a pipe
$state = "$Q\checkin-state.json"
function Log($msg) { Add-Content "$Q\log\runner.log" "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  check-in: $msg" }
$s = if (Test-Path $state) { Get-Content $state -Raw | ConvertFrom-Json } else { [pscustomobject]@{ weekly = 0; resets = 0; fingerprint = '' } }
$now = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds()

# 1. Near the weekly limit: skip until it resets.
# ponytail: uses the usage seen on the previous check-in (free); heavy use in between is noticed one run late.
if ($s.weekly -ge $WeeklyStop -and $now -lt $s.resets) { Log ("skipped: weekly usage {0:P0}" -f $s.weekly); exit }

# 2. Is anything else working? A running `codex exec`, or a commit on any branch in the last hour.
Set-Location $Repo
git fetch -q origin 2>$null
$codex = @(Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'codex(\.js|\.exe)"? exec' }).Count
$newest = [int64](git for-each-ref --sort=-committerdate --count=1 --format='%(committerdate:unix)' refs/heads refs/remotes)
$busy = $codex -gt 0 -or ($now - $newest) -lt 3600

# 3. Nothing new since last time and no chance to claim work: skip without calling Claude.
$finished = (Get-ChildItem "$Q\done", "$Q\failed" -Filter *.job | ForEach-Object Name) -join ','
$queued = @(Get-ChildItem "$Q\jobs\*.job", "$Q\running\*.job").Count
$fp = "$(git rev-parse origin/main:WORK-QUEUE.md 2>$null)|$finished|$queued"
if ($busy -and $fp -eq $s.fingerprint) { Log 'skipped: nothing new and another session is working'; exit }

$facts = @(
    "- Another session is working right now: $(if ($busy) {'yes'} else {'no'}) (codex exec processes: $codex; newest commit on any branch: $([DateTimeOffset]::FromUnixTimeSeconds($newest).LocalDateTime))."
    "- Jobs waiting: $(@(Get-ChildItem "$Q\jobs\*.job").Count); running: $(@(Get-ChildItem "$Q\running\*.job").Count)."
    "- GPU now: $(nvidia-smi --query-gpu=utilization.gpu,memory.used,memory.total --format=csv,noheader)."
) -join "`n"
$prompt = (Get-Content "$PSScriptRoot\checkin-prompt.md" -Raw).Replace('{{FACTS}}', $facts)

$out = "$Q\log\checkin-$(Get-Date -Format yyyyMMdd-HHmm).jsonl"
$prompt | claude -p --model $Model --permission-mode auto --max-turns 60 --output-format stream-json --verbose > $out 2>&1
Log "ran ($Model), exit $LASTEXITCODE, transcript $(Split-Path $out -Leaf)"

# 4. Remember the weekly usage the CLI reported, for the next run's skip check.
$rl = Get-Content $out | Where-Object { $_ -match '"rate_limit_event"' } | Select-Object -Last 1 | ConvertFrom-Json
$w = $rl.rate_limit_info.unifiedWindows.seven_day
if ($w) { $s.weekly = [double]$w.utilization; $s.resets = [int64]$w.resetsAt }
$s.fingerprint = $fp
$s | ConvertTo-Json | Set-Content $state
