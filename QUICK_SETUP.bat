@echo off
echo ========================================
echo  Multilingual Code Runner - Quick Setup
echo ========================================
echo.

echo Step 1: Checking if Git is available...
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Git not found. Please install Git first:
    echo 1. Go to https://git-scm.com/download/win
    echo 2. Download and install with "Add Git to PATH" checked
    echo 3. Restart this script after installation
    echo.
    pause
    exit /b 1
)

echo Git found! ✓
echo.

echo Step 2: Initializing Git repository...
git init
if %errorlevel% neq 0 (
    echo Error: Failed to initialize Git
    pause
    exit /b 1
)

echo Step 3: Adding all files...
git add .
if %errorlevel% neq 0 (
    echo Error: Failed to add files
    pause
    exit /b 1
)

echo Step 4: Creating initial commit...
git commit -m "Initial commit: Multilingual Code Runner with 20+ languages"
if %errorlevel% neq 0 (
    echo Error: Failed to create commit
    pause
    exit /b 1
)

echo Step 5: Setting up remote repository...
git remote add origin https://github.com/NituHooda/multilingual-code-runner.git
if %errorlevel% neq 0 (
    echo Error: Failed to add remote
    pause
    exit /b 1
)

echo Step 6: Setting main branch...
git branch -M main
if %errorlevel% neq 0 (
    echo Error: Failed to set main branch
    pause
    exit /b 1
)

echo Step 7: Pushing to GitHub...
git push -u origin main
if %errorlevel% neq 0 (
    echo Error: Failed to push to GitHub
    echo This might be due to authentication issues
    echo Please check your GitHub credentials
    pause
    exit /b 1
)

echo.
echo ========================================
echo  SUCCESS! Repository created! ✓
echo ========================================
echo.
echo Your repository is now live at:
echo https://github.com/NituHooda/multilingual-code-runner
echo.
echo Features included:
echo - 20+ languages (15 Indian + 6 International)
echo - Beautiful responsive UI
echo - Real-time code execution
echo - Complete documentation
echo - MIT License
echo.
pause
