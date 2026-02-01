# Agri-Llama Launcher Script
Write-Host "Activating Agri-Llama virtual environment..." -ForegroundColor Green

# Activate the virtual environment
& ".\venv\Scripts\Activate.ps1"

if ($LASTEXITCODE -ne 0) {
    Write-Host "Error: Failed to activate virtual environment." -ForegroundColor Red
    Write-Host "Please make sure the venv directory exists and contains a valid virtual environment." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Virtual environment activated successfully." -ForegroundColor Green
Write-Host "Starting Agri-Llama RAG system..." -ForegroundColor Cyan

# Run the main script
python main.py

Write-Host ""
Write-Host "Agri-Llama session ended." -ForegroundColor Blue
Read-Host "Press Enter to exit"