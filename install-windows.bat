@echo off
REM Thaikilavi - Windows Installation Script
REM This installs everything step by step to avoid errors

echo.
echo ====================================================
echo   🦚 THAIKILAVI - Windows Installation
echo ====================================================
echo.

REM Check if venv exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
    echo ✅ Virtual environment created!
    echo.
)

REM Activate venv
echo Activating virtual environment...
call venv\Scripts\activate

REM Upgrade pip
echo.
echo Upgrading pip, setuptools, and wheel...
python -m pip install --upgrade pip setuptools wheel
echo ✅ Pip upgraded!

REM Install PyTorch first (required for Whisper)
echo.
echo Installing PyTorch (this may take a few minutes)...
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cpu
echo ✅ PyTorch installed!

REM Install Whisper separately
echo.
echo Installing OpenAI Whisper...
pip install openai-whisper
echo ✅ Whisper installed!

REM Install everything else
echo.
echo Installing other dependencies...
pip install fastapi uvicorn[standard] python-multipart
pip install sqlalchemy anthropic openai
pip install soundfile pydub
pip install python-dotenv pydantic pydantic-settings
pip install python-dateutil requests
pip install streamlit plotly pandas pillow
pip install pytest
echo ✅ All dependencies installed!

echo.
echo ====================================================
echo   ✨ Installation Complete!
echo ====================================================
echo.
echo Next steps:
echo 1. Get FREE API key from: https://build.nvidia.com/
echo 2. Run: copy .env.example .env
echo 3. Edit .env and add your NVIDIA_API_KEY
echo 4. Run: python scripts\init_db.py
echo 5. Start backend: python -m uvicorn backend.main:app --reload
echo 6. Start frontend: streamlit run app.py
echo.
echo 🦚 Thaikilavi is ready to help you grow!
echo.
pause
