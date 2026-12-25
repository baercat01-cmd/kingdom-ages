# Render queue runner. No AI. Task Scheduler runs it every 5 minutes (install.ps1).
#   runner.ps1            one tick: tidy, start the next GPU job if the GPU is idle, the next CPU job if none runs
#   runner.ps1 -Run X.job run one job to the end (the tick starts this, detached)
# Queue folder: C:\Users\baerc\KingsData\render-queue  (jobs\ running\ done\ failed\ log\)
param([string]$Run, [string]$Q = 'C:\Users\baerc\KingsData\render-queue')
$ErrorActionPreference = 'Stop'
foreach ($d in 'jobs', 'running', 'done', 'failed', 'log') { New-Item -ItemType Directory -Force "$Q\$d" | Out-Null }
$self = $MyInvocation.MyCommand.Path

function Log($msg) { Add-Content "$Q\log\runner.log" "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $msg" }

function Read-Job($path) {
    $j = @{ gpu = 'no'; priority = 50; cwd = $Q; command = ''; skip_if_exists = ''; retry_on = '' }
    foreach ($line in Get-Content $path) {
        if ($line -match '^\s*([a-z_]+)\s*:\s*(.*?)\s*$') { $j[$Matches[1]] = $Matches[2] }
    }
    $j.gpu = $j.gpu -match '^(yes|true|gpu)$'
    $j.priority = [int]$j.priority
    $j
}

# Move a job file without overwriting: an old done\X.job gets a time-stamped name instead.
function Move-Job($path, $dir) {
    $dest = Join-Path "$Q\$dir" (Split-Path $path -Leaf)
    if (Test-Path $dest) { $dest = $dest -replace '\.job$', ".$(Get-Date -Format yyyyMMdd-HHmmss).job" }
    Move-Item $path $dest
}

# ---------- one job, run to the end ----------
if ($Run) {
    $name = [IO.Path]::GetFileNameWithoutExtension($Run)
    $j = Read-Job $Run
    $out = "$Q\log\$name.log"
    Add-Content $out "`r`n===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  start: $($j.command)"
    # The command runs as one line of a .cmd file (so write it as you would in cmd; %% for a literal %).
    # Both streams go to the job's log.
    $bat = "$Q\running\$name.cmd"
    Set-Content $bat -Encoding ASCII "@echo off`r`ncd /d `"$($j.cwd)`"`r`n($($j.command)) >> `"$out`" 2>&1"
    & cmd.exe /c $bat
    $code = $LASTEXITCODE
    Remove-Item $bat
    Add-Content $out "===== $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  exit $code"
    Remove-Item "$Q\running\$name.pid" -ErrorAction SilentlyContinue
    $tail = Get-Content $out -Tail 200 | Out-String
    # A job that keeps sending itself back blocks everything behind it (one did for six days, 1,400 tries): 12 tries, then it's out.
    $tries = @(Select-String -Path $out -Pattern '^===== .* start:').Count
    if ($j.retry_on -and $tail -match $j.retry_on -and $tries -ge 12) { Move-Job $Run 'failed'; Log "$name GAVE UP after $tries tries (output matched '$($j.retry_on)'; see log\$name.log)" }
    elseif ($j.retry_on -and $tail -match $j.retry_on) { Move-Job $Run 'jobs'; Log "$name back in the queue (output matched '$($j.retry_on)')" }
    elseif ($code -eq 0) { Move-Job $Run 'done'; Log "$name done" }
    else { Move-Job $Run 'failed'; Log "$name FAILED, exit $code (see log\$name.log)" }
    exit
}

# ---------- tick ----------
$procs = Get-CimInstance Win32_Process | Select-Object ProcessId, CommandLine

# 1. Jobs whose runner died (reboot, crash) go back to the queue and run again.
foreach ($f in Get-ChildItem "$Q\running\*.job") {
    $pidFile = $f.FullName -replace '\.job$', '.pid'
    $alive = (Test-Path $pidFile) -and ($procs | Where-Object { $_.ProcessId -eq [int](Get-Content $pidFile) -and $_.CommandLine -match [regex]::Escape($f.Name) })
    if (-not $alive) { Remove-Item $pidFile -ErrorAction SilentlyContinue; Move-Job $f.FullName 'jobs'; Log "$($f.BaseName) requeued: its runner is gone (reboot?)" }
}

# 1b. Every newly trained face model gets its test pictures on the laptop GPU (Cody, 2026-12-20: "should just be a standard thing").
$K = 'C:\Users\baerc\KingsData'
Get-ChildItem "$K\trained" -Directory | Where-Object { (Test-Path "$($_.FullName)\.complete") -and -not (Test-Path "$K\look\model-tests\$($_.Name)") } | ForEach-Object {
    $jf = "$Q\jobs\q000-model-test-$($_.Name).job"
    if (-not (Test-Path $jf) -and -not (Test-Path "$Q\running\q000-model-test-$($_.Name).job")) {
        Set-Content -Encoding utf8 $jf "# Test pictures for the new face model $($_.Name) (added by runner.ps1 step 1b).`ngpu: yes`npriority: 5`ncwd: $K\wt-render-queue`ncommand: `"C:\Program Files\Git\bin\bash.exe`" tools/model_test.sh $($_.Name)`nskip_if_exists: $K\look\model-tests\$($_.Name)"
        Log "q000-model-test-$($_.Name) queued" } }

$running = @(Get-ChildItem "$Q\running\*.job" | ForEach-Object { Read-Job $_.FullName })
$pending = @(Get-ChildItem "$Q\jobs\*.job" | ForEach-Object { $j = Read-Job $_.FullName; $j.path = $_.FullName; $j.name = $_.BaseName; $j } |
    Sort-Object { $_.priority }, { $_.name })

# 2. Jobs whose result already exists count as done without running.
$pending = @($pending | Where-Object {
    if ($_.skip_if_exists -and (Test-Path $_.skip_if_exists)) { Move-Job $_.path 'done'; Log "$($_.name) skipped: $($_.skip_if_exists) exists"; $false } else { $true } })

# 3. GPU idle = none of our GPU jobs running, no trainer or other GPU queue running, and under 15 % busy on 3 samples.
# ponytail: busy patterns are the trainers and watchers on this laptop today; add a pattern when a new one appears.
$busyPattern = 'run\.py config/|queue-servant\.sh|KingsData\\voices\\|tools/voices/'  # ponytail: a running voice job holds the GPU too
function Gpu-Idle {
    if ($running | Where-Object { $_.gpu }) { return $false }
    if ($procs | Where-Object { $_.CommandLine -match $busyPattern }) { return $false }
    for ($i = 0; $i -lt 3; $i++) {
        try { $u = [int](& nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader,nounits | Select-Object -First 1) } catch { return $false }
        if ($u -ge 15) { return $false }
        Start-Sleep 3
    }
    $true
}

function Start-QueueJob($j) {
    $dest = "$Q\running\$($j.name).job"
    Move-Item $j.path $dest
    # Started through WMI so it is not a child of this scheduled task and keeps running after the tick ends.
    $cmd = "powershell.exe -NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File `"$self`" -Run `"$dest`" -Q `"$Q`""
    $r = Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{ CommandLine = $cmd; CurrentDirectory = $Q }
    if ($r.ReturnValue -ne 0) { Move-Item $dest $j.path; Log "$($j.name) could not start (WMI $($r.ReturnValue))"; return }
    Set-Content "$Q\running\$($j.name).pid" $r.ProcessId
    Log "$($j.name) started ($(if ($j.gpu) {'GPU'} else {'CPU'}), pid $($r.ProcessId))"
}

$nextGpu = $pending | Where-Object { $_.gpu } | Select-Object -First 1
$nextCpu = $pending | Where-Object { -not $_.gpu } | Select-Object -First 1
# Picture and clip jobs talk to ComfyUI on 127.0.0.1:8188; start it (detached) when one is next and it is down, and wait for the next tick.
# ponytail: pattern names today's ComfyUI callers; add one when a new script uses ComfyUI.
$comfyPattern = 'look\.py|model_test\.sh|prologue-sample|beersheba-look|prologue-motion'
$comfyUp = { try { $c = New-Object Net.Sockets.TcpClient; $c.Connect('127.0.0.1', 8188); $c.Close(); $true } catch { $false } }
if ($nextGpu -and $nextGpu.command -match $comfyPattern -and -not (& $comfyUp)) {
    $cp = 'C:\Users\baerc\ComfyUI\ComfyUI_windows_portable'
    Invoke-CimMethod Win32_Process -MethodName Create -Arguments @{ CommandLine = "`"$cp\python_embeded\python.exe`" -s ComfyUI\main.py --windows-standalone-build --disable-auto-launch"; CurrentDirectory = $cp } | Out-Null
    Log "ComfyUI was down; started it for $($nextGpu.name)"
} elseif ($nextGpu -and (Gpu-Idle)) { Start-QueueJob $nextGpu }
if ($nextCpu -and -not ($running | Where-Object { -not $_.gpu })) { Start-QueueJob $nextCpu }

# 4. Keep the laptop awake while anything is queued or running: hold "system required" until just before the next tick.
# ponytail: does not beat closing the lid; set the lid action to "Do nothing" on AC if the lid gets closed.
if (Get-ChildItem "$Q\jobs\*.job", "$Q\running\*.job") {
    Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
    [W.P]::SetThreadExecutionState([uint32]2147483649) | Out-Null   # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
    Start-Sleep 270
}
