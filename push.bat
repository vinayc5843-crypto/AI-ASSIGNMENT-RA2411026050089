@echo off
echo ======================================================
echo 🤖 AI ASSIGNMENT AUTO-UPLOADER (RA2411026050089)
echo ======================================================
echo.
cd /d "%~dp0"
git init
git add .
git commit -m "Final: Premium UI and Python Solvers for submission"
git branch -M main
git remote add origin https://github.com/vinayc5843-crypto/AI-ASSIGNMENT-RA2411026050089.git
git push -u origin main --force
echo.
echo ✅ PROJECT UPLOADED TO GITHUB SUCCESSFULLY!
pause
