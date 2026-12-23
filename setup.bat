@echo off
setlocal DisableDelayedExpansion

REM ============================================
REM Django Project Setup - Windows
REM ============================================

cd /d "%~dp0"

set "PROJECT_DIR=%~dp0WooToDo"
set "REQ_FILE=%~dp0req.txt"
set "VENV_DIR=%~dp0venv"

set "HOST=127.0.0.1"
set "PORT=8000"

set "PIP_INDEX_URL="

echo.
echo ============================================
echo          Django Project Launcher
echo ============================================
echo.

REM ============================================
REM 1. Check required files
REM ============================================

echo [1/8] Checking project files...

if not exist "%REQ_FILE%" (
    echo ERROR: Requirements file not found!
    goto :error
)

if not exist "%PROJECT_DIR%\manage.py" (
    echo ERROR: manage.py not found!
    goto :error
)

echo Project files found.

REM ============================================
REM 2. Check Python installation
REM ============================================

echo.
echo [2/8] Checking Python installation...

where py >nul 2>&1

if not errorlevel 1 (
    set "PYTHON=py -3"
    goto :python_found
)

where python >nul 2>&1

if not errorlevel 1 (
    set "PYTHON=python"
    goto :python_found
)

echo ERROR: Python is not installed or not added to PATH.
echo Install Python and enable "Add Python to PATH".
goto :error

:python_found

echo Python installation found.

%PYTHON% --version

if errorlevel 1 goto :error

REM ============================================
REM 3. Select pip mirror
REM ============================================

echo.
echo [3/8] Select pip mirror...

echo 1. Use default pip index
echo 2. Enter custom pip mirror

set /p "MIRROR_CHOICE=Your choice [1/2] (default: 1): "

if not defined MIRROR_CHOICE set "MIRROR_CHOICE=1"

if "%MIRROR_CHOICE%"=="2" (
    set /p "PIP_INDEX_URL=Enter mirror URL: "
)

if not "%MIRROR_CHOICE%"=="1" if not "%MIRROR_CHOICE%"=="2" (
    echo Invalid choice. Using default pip index.
)

REM ============================================
REM 4. Create or repair virtual environment
REM ============================================

echo.
echo [4/8] Checking virtual environment...

if exist "%VENV_DIR%\Scripts\activate.bat" (
    if exist "%VENV_DIR%\Scripts\python.exe" (
        echo Virtual environment is valid.
        goto :venv_ready
    )
)

echo Virtual environment is missing or incomplete.

if exist "%VENV_DIR%" (
    echo Removing incomplete virtual environment...
    rmdir /s /q "%VENV_DIR%"
)

echo Creating virtual environment...

%PYTHON% -m venv "%VENV_DIR%"

if errorlevel 1 (
    echo ERROR: Failed to create virtual environment.
    goto :error
)

if not exist "%VENV_DIR%\Scripts\activate.bat" (
    echo ERROR: Virtual environment activation script not found.
    goto :error
)

:venv_ready

echo Virtual environment is ready.

REM ============================================
REM 5. Activate virtual environment
REM ============================================

echo.
echo [5/8] Activating virtual environment...

call "%VENV_DIR%\Scripts\activate.bat"

if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment.
    goto :error
)

echo Virtual environment activated.

python --version

REM ============================================
REM 6. Install dependencies
REM ============================================

echo.
echo [6/8] Installing dependencies...

echo Upgrading pip...

if defined PIP_INDEX_URL (
    python -m pip install --upgrade pip --index-url "%PIP_INDEX_URL%"
) else (
    python -m pip install --upgrade pip
)

if errorlevel 1 goto :error

echo Installing requirements...

if defined PIP_INDEX_URL (
    python -m pip install -r "%REQ_FILE%" --index-url "%PIP_INDEX_URL%"
) else (
    python -m pip install -r "%REQ_FILE%"
)

if errorlevel 1 goto :error

echo Dependencies installed successfully.

REM ============================================
REM 7. Django checks and database migrations
REM ============================================

echo.
echo [7/8] Preparing Django project...

cd /d "%PROJECT_DIR%"

echo.
echo Checking Django configuration...

python manage.py check

if errorlevel 1 goto :error

echo Django configuration is valid.

echo.
echo Checking database migrations...

python manage.py showmigrations

if errorlevel 1 goto :error

echo.
echo Applying database migrations...

python manage.py migrate --noinput

if errorlevel 1 goto :error

echo Database is ready.

echo.
echo Checking migration status...

python manage.py showmigrations --plan

if errorlevel 1 goto :error

REM ============================================
REM 8. Run Django server
REM ============================================

echo.
echo ============================================
echo          Starting Django Server
echo ============================================
echo.
echo Project: %PROJECT_DIR%
echo Address: http://%HOST%:%PORT%
echo.
echo Press CTRL+C to stop the server.
echo.

python manage.py runserver %HOST%:%PORT%

echo.
echo Django server stopped.

goto :finish

REM ============================================
REM Error handling
REM ============================================

:error

echo.
echo ============================================
echo ERROR: Setup process failed!
echo ============================================

:finish

echo.
pause

endlocal
