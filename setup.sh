
#!/bin/bash

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# ============================================
# 1. Path Configuration
# ============================================

BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

PROJECT_DIR="$BASE_DIR/WooToDo"
REQ_FILE="$BASE_DIR/req.txt"
VENV_DIR="$BASE_DIR/venv"

HOST="127.0.0.1"
PORT="8000"

echo -e "${GREEN}=== Django Project Setup ===${NC}"

# ============================================
# 2. Check Required Files
# ============================================

if [ ! -f "$REQ_FILE" ]; then
    echo -e "${RED}Error: req.txt file not found!${NC}"
    exit 1
fi

if [ ! -f "$PROJECT_DIR/manage.py" ]; then
    echo -e "${RED}Error: manage.py file not found!${NC}"
    echo -e "${YELLOW}Project directory: $PROJECT_DIR${NC}"
    exit 1
fi

# ============================================
# 3. Select pip Mirror
# ============================================

PIP_INDEX_ARGS=()

echo
echo "======================================"
echo "          Select pip Mirror"
echo "======================================"

echo "1) Use the default pip mirror"
echo "2) Enter a custom mirror URL"

read -r -p "Your choice [1/2]: " mirror_choice

case "${mirror_choice:-1}" in

    1)
        echo "Using the default pip mirror."
        ;;

    2)
        read -r -p "Enter the mirror URL: " mirror_url

        if [[ -n "$mirror_url" ]]; then
            PIP_INDEX_ARGS=(--index-url "$mirror_url")
            echo "Selected mirror: $mirror_url"
        else
            echo "The URL is empty. Using the default pip mirror."
        fi
        ;;

    *)
        echo "Invalid choice. Using the default pip mirror."
        ;;

esac

echo
echo "Setup will continue in 2 seconds..."
sleep 2

# ============================================
# 4. Create and Validate Virtual Environment
# ============================================

if [ ! -f "$VENV_DIR/bin/activate" ] || [ ! -x "$VENV_DIR/bin/python" ]; then

    echo -e "${YELLOW}Virtual environment does not exist or is incomplete.${NC}"

    # Back up the incomplete virtual environment
    if [ -d "$VENV_DIR" ]; then

        BACKUP_DIR="${VENV_DIR}.backup.$(date +%Y%m%d_%H%M%S)"

        echo -e "${YELLOW}Moving incomplete virtual environment to: $BACKUP_DIR${NC}"

        mv "$VENV_DIR" "$BACKUP_DIR"

    fi

    echo -e "${YELLOW}Creating a new virtual environment...${NC}"

    if ! python3 -m venv "$VENV_DIR"; then

        echo -e "${RED}Error: Failed to create the virtual environment!${NC}"
        echo "Run the following command:"

        echo "sudo apt install python3-venv"

        exit 1

    fi

    echo -e "${GREEN}Virtual environment created successfully.${NC}"

else

    echo -e "${GREEN}Virtual environment is valid.${NC}"

fi

# ============================================
# 5. Activate Virtual Environment
# ============================================

echo -e "${YELLOW}Activating virtual environment...${NC}"

source "$VENV_DIR/bin/activate"

if [ -z "$VIRTUAL_ENV" ]; then
    echo -e "${RED}Error: Failed to activate the virtual environment!${NC}"
    exit 1
fi

echo -e "${GREEN}Virtual environment activated successfully.${NC}"

echo "Python executable: $(which python)"
echo "Python version: $(python --version)"

# ============================================
# 7. Install Required Packages
# ============================================

echo -e "${YELLOW}Installing required packages...${NC}"

python -m pip install \
    -r "$REQ_FILE" \
    "${PIP_INDEX_ARGS[@]}"

echo -e "${GREEN}All packages have been installed successfully.${NC}"

# ============================================
# 8. Prepare Django Project
# ============================================

echo
echo -e "${GREEN}=== Preparing and Running Django Project ===${NC}"

cd "$PROJECT_DIR"

echo "Project directory: $PROJECT_DIR"
echo "Host: $HOST"
echo "Port: $PORT"

# ============================================
# 8.1 Check Django Configuration
# ============================================

echo
echo -e "${YELLOW}[1/4] Checking Django project configuration...${NC}"

python manage.py check

echo -e "${GREEN}✓ Django configuration is valid.${NC}"

# ============================================
# 8.2 Check Migration Status
# ============================================

echo
echo -e "${YELLOW}[2/4] Checking database migration status...${NC}"

python manage.py showmigrations

# ============================================
# 8.3 Create and Apply Migrations
# ============================================

echo
echo -e "${YELLOW}[3/4] Creating and updating the database...${NC}"

python manage.py makemigrations
python manage.py migrate --noinput

echo -e "${GREEN}✓ Database is ready.${NC}"

# ============================================
# 8.4 Final Migration Check
# ============================================

echo
echo -e "${YELLOW}[4/4] Performing final migration check...${NC}"

python manage.py showmigrations --plan

echo -e "${GREEN}✓ All available migrations have been applied.${NC}"

# ============================================
# 9. Run Django Development Server
# ============================================

echo
echo -e "${GREEN}=== Starting Django Development Server ===${NC}"

echo "Server address: http://$HOST:$PORT"

python manage.py runserver "$HOST:$PORT"

