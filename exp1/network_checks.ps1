# Computer Networks Lab - Experiment 1 (PowerShell version)
# Runs the same checks as run_network_checks.bat and saves the output to
# network_report.ps1.txt

$outputFile = Join-Path $PSScriptRoot "network_report.ps1.txt"

function Write-Section {
    param([string]$Title, [scriptblock]$Action)
    $line = "===== $Title ====="
    Write-Host $line
    Add-Content -Path $outputFile -Value $line
    try {
        $result = & $Action 2>&1
        $result | ForEach-Object {
            Write-Host $_
            Add-Content -Path $outputFile -Value $_
        }
    }
    catch {
        $message = "ERROR: " + $_.Exception.Message
        Write-Host $message
        Add-Content -Path $outputFile -Value $message
    }
    Add-Content -Path $outputFile -Value ""
}

if (Test-Path $outputFile) { Remove-Item $outputFile }

Add-Content -Path $outputFile -Value "Computer Networks Lab - Experiment 1"
Add-Content -Path $outputFile -Value ("Date: " + (Get-Date))
Add-Content -Path $outputFile -Value ("Computer: " + $env:COMPUTERNAME)
Add-Content -Path $outputFile -Value ""

Write-Section "1. ipconfig"            { ipconfig }
Write-Section "2. ipconfig /all"       { ipconfig /all }
Write-Section "3. ping 127.0.0.1"      { ping -n 4 127.0.0.1 }
Write-Section "4. ping 192.168.1.1"    { ping -n 4 192.168.1.1 }
Write-Section "5. ping 8.8.8.8"        { ping -n 4 8.8.8.8 }
Write-Section "6. nslookup google.com" { nslookup google.com }
Write-Section "7. tracert google.com"  { tracert -d google.com }
Write-Section "8. getmac"              { getmac }

Write-Host ""
Write-Host "All commands finished. Output saved to: $outputFile"
