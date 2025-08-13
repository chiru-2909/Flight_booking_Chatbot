@echo off
set SCRIPT_DIR=%~dp0
set SHORTCUT_PATH=%USERPROFILE%\Desktop\Airline Chatbot.lnk
powershell -Command "$s=(New-Object -COM WScript.Shell).CreateShortcut('%SHORTCUT_PATH%');$s.TargetPath='%SCRIPT_DIR%run_app.vbs';$s.IconLocation='%SCRIPT_DIR%airline_icon.ico';$s.WorkingDirectory='%SCRIPT_DIR%';$s.Save()"
echo Shortcut created on Desktop.
pause
