@echo off
REM Wrapper to run the simulator from anywhere.
REM Usage examples:
REM   run_sim rr 2 "P1:burst=5,at=0;P2:burst=3,at=1;P3:burst=8,at=2" --plot

set SCRIPT_DIR=%~dp0
set PY=%LOCALAPPDATA%\Programs\Python\Python312\python.exe

set ALGO=%1
set Q=%2
set PROCS=%3

if "%ALGO%"=="" (
  echo Usage: run_sim ^<algo^> ^<quantum^> ^"<processes^>" [extra args]
  echo Example: run_sim rr 2 "P1:burst=5,at=0;P2:burst=3,at=1" --plot
  exit /b 1
)

shift
shift
shift

"%PY%" "%SCRIPT_DIR%cli.py" --algo %ALGO% --quantum %Q% --processes %PROCS% %*
