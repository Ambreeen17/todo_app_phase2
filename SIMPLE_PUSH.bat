@echo off
REM Simple TODO App Push Script
REM Run this in your GitHub repository directory after cloning

echo.
echo TODO App - Push to GitHub
echo.

REM Copy files
echo Copying TODO App files...
xcopy C:\TODO-APP\src .\src /E /I /Y /Q
xcopy C:\TODO-APP\tests .\tests /E /I /Y /Q
copy C:\TODO-APP\pyproject.toml . /Y
copy C:\TODO-APP\.gitignore . /Y
copy C:\TODO-APP\README.md . /Y
copy C:\TODO-APP\SPEC.md . /Y
copy C:\TODO-APP\QUICK_REFERENCE.md . /Y
copy C:\TODO-APP\GETTING_STARTED.md . /Y
copy C:\TODO-APP\BUILD_SUMMARY.md . /Y
copy C:\TODO-APP\FEATURE_VERIFICATION.md . /Y
copy C:\TODO-APP\DEPLOYMENT_GUIDE.md . /Y

echo Files copied successfully!
echo.

REM Git commands
echo Adding files to git...
git add .

echo Committing...
git commit -m "Add TODO App Phase 1: Complete implementation with CRUD operations, 80 tests, and comprehensive documentation"

echo Pushing to GitHub...
git push origin main

if %ERRORLEVEL% NEQ 0 (
    echo Push to main failed. Trying master...
    git push origin master
)

echo.
echo Done! Your TODO App is now on GitHub.
echo.
pause
