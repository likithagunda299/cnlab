@echo off
rem Computer Networks Lab - Experiment 1
rem Runs the network commands and saves all output to network_report.txt

setlocal
set "OUTPUT_FILE=%~dp0network_report.txt"

if exist "%OUTPUT_FILE%" del "%OUTPUT_FILE%"

echo Computer Networks Lab - Experiment 1 > "%OUTPUT_FILE%"
echo Date: %DATE% %TIME% >> "%OUTPUT_FILE%"
echo Computer: %COMPUTERNAME% >> "%OUTPUT_FILE%"
echo. >> "%OUTPUT_FILE%"

echo ===== 1. ipconfig =====
echo ===== 1. ipconfig ===== >> "%OUTPUT_FILE%"
ipconfig >> "%OUTPUT_FILE%" 2>&1

echo ===== 2. ipconfig /all =====
echo ===== 2. ipconfig /all ===== >> "%OUTPUT_FILE%"
ipconfig /all >> "%OUTPUT_FILE%" 2>&1

echo ===== 3. ping 127.0.0.1 =====
echo ===== 3. ping 127.0.0.1 ===== >> "%OUTPUT_FILE%"
ping -n 4 127.0.0.1 >> "%OUTPUT_FILE%" 2>&1

echo ===== 4. ping 192.168.1.1 =====
echo ===== 4. ping 192.168.1.1 ===== >> "%OUTPUT_FILE%"
ping -n 4 192.168.1.1 >> "%OUTPUT_FILE%" 2>&1

echo ===== 5. ping 8.8.8.8 =====
echo ===== 5. ping 8.8.8.8 ===== >> "%OUTPUT_FILE%"
ping -n 4 8.8.8.8 >> "%OUTPUT_FILE%" 2>&1

echo ===== 6. nslookup google.com =====
echo ===== 6. nslookup google.com ===== >> "%OUTPUT_FILE%"
nslookup google.com >> "%OUTPUT_FILE%" 2>&1

echo ===== 7. tracert google.com =====
echo ===== 7. tracert google.com ===== >> "%OUTPUT_FILE%"
tracert -d google.com >> "%OUTPUT_FILE%" 2>&1

echo ===== 8. getmac =====
echo ===== 8. getmac ===== >> "%OUTPUT_FILE%"
getmac >> "%OUTPUT_FILE%" 2>&1

echo.
echo All commands finished.
echo Output saved to: "%OUTPUT_FILE%"
endlocal
