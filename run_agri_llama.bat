@echo off
echo Activating Agri-Llama virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo Error: Failed to activate virtual environment.
    echo Please make sure the venv directory exists and contains a valid virtual environment.
    pause
    exit /b 1
)

echo Virtual environment activated successfully.
echo Starting Agri-Llama RAG system...
python main.py

echo.
echo Agri-Llama session ended.
pause