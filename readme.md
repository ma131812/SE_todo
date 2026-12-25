# WooToDo

A Django project for task management (To-Do List) with user authentication support.

---

## Prerequisites

Before you begin, make sure the following are installed on your system:

### 1. Install Python

- **Minimum required version:** Python 3.12 or higher
- Check if Python is installed:

```bash
python --version
```

or on Linux/macOS:

```bash
python3 --version
```

If it's not installed, download it from the official site: https://www.python.org/downloads/

> **Windows users:** During installation, make sure to check **"Add Python to PATH"**.

### 2. Make sure the `venv` module is installed

The `venv` module usually comes bundled with Python, but on some Linux distributions (e.g. Ubuntu/Debian) it must be installed separately.

Check if `venv` is installed:

```bash
python3 -m venv --help
```

If you get an error, install it:

**Ubuntu / Debian:**
```bash
sudo apt update
sudo apt install python3-venv
```

**Fedora:**
```bash
sudo dnf install python3-libs
```

**Arch Linux:**
```bash
sudo pacman -S python
```

**Windows:** Usually installed with Python by default; no extra steps needed.

---

## Installation & Setup

### Step 1: Navigate to the project folder

```bash
cd WooToDo
```

### Step 2: Run the setup script

Depending on your operating system, run one of the following:

**Windows:**
```bash
setup.bat
```

**Linux / macOS:**
```bash
chmod +x setup.sh
./setup.sh
```

This script automatically performs the following:

- Creates a virtual environment (`venv`)
- Activates the virtual environment
- Installs the required packages from `req.txt`
- Runs database migrations (`migrate`)
- Runs the project on localhost at `127.0.0.1:8000/`

---

## Project Structure

```
WooToDo/
├── WooToDo/              # Main project folder
│   ├── WooToDo/          # Django settings
│   ├── authentication/   # Authentication app
│   ├── todo/             # Task management app
│   ├── media/            # User-uploaded files
│   ├── static/           # Static files
│   ├── manage.py
│   └── db.sqlite3
├── req.txt               # List of required packages
├── setup.bat             # Setup script for Windows
├── setup.sh              # Setup script for Linux
└── README.md
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `python: command not found` | Python is not installed or not added to PATH. |
| `No module named venv` | Install the `python3-venv` package (see Prerequisites). |
| `Permission denied` when running `setup.sh` | Run `chmod +x setup.sh`. |
| `port already in use` error | Run the server on a different port: `python manage.py runserver 8080` |

---

## Running Automated Tests

The tests are written using Django's built-in framework (`django.test.TestCase`) and are located in the `todo/tests.py` file. No additional tools need to be installed.

### Prerequisites

- Python (the same version used to run the project)
- Dependencies installed from the `req.txt` file

In the project root directory (next to `req.txt`):

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r req.txt
```

### Running All Tests

```bash
cd WooToDo
python manage.py test
```

To see the name and result of each test:

```bash
python manage.py test -v 2
```

### Running a Subset of Tests

```bash
# Only the todo app tests
python manage.py test todo

# Only a single test class
python manage.py test todo.tests.TaskListCRUDTests

# Only a single test case (example: TC-02)
python manage.py test todo.tests.TaskListCRUDTests.test_TC02_reject_empty_title
```

### Expected Result

If all tests pass, the output at the end of the run will look similar to:

```
Ran 12 tests in 0.xxx s

OK
```

If a test fails, its name (e.g., `test_TC06_reject_title_with_151_characters`) and the expected/actual values are displayed.

### Notes

- The tests run against a temporary database that Django creates itself and deletes after the run; therefore, the `db.sqlite3` file and the application's real data remain unchanged.
- There is no need to run `migrate` or have the server (`runserver`) running before the tests.
- Each test function name matches the test case ID in the "Test Cases" document (`test_TC01_…` through `test_TC12_…`).

### List of Tests

| ID | Subject | Technique | Type |
|----|---------|-----------|------|
| TC-01 | Create a task with a valid title | EP | Positive |
| TC-02 | Reject an empty title | EP | Negative |
| TC-03 | Reject a whitespace-only title | EP | Negative |
| TC-04 | Accept a 149-character title | BVA | Positive |
| TC-05 | Accept a 150-character title | BVA | Positive |
| TC-06 | Reject a 151-character title | BVA | Negative |
| TC-07 | Display only incomplete tasks | — | Positive |
| TC-08 | Edit title and description | — | Positive |
| TC-09 | Toggle task status | — | Positive |
| TC-10 | Delete a task | — | Positive |
| TC-11 | Edit with a non-existent ID | EP | Negative |
| TC-12 | Data persistence in the database | — | Positive |

---

## License

This project was developed for educational and personal purposes.

---

# WooToDo

یک پروژه Django برای مدیریت کارها (To-Do List) با پشتیبانی از احراز هویت کاربران.

---

## پیش‌نیازها

قبل از شروع، مطمئن شوید که موارد زیر روی سیستم شما نصب هستند:

### ۱. نصب Python

- **حداقل نسخه موردنیاز:** Python 3.12 یا بالاتر
- بررسی نصب بودن Python:

```bash
python --version
```

یا در لینوکس/مک:

```bash
python3 --version
```

اگر نصب نیست، از سایت رسمی دانلود و نصب کنید: https://www.python.org/downloads/

> **کاربران ویندوز:** در هنگام نصب، حتماً گزینه **"Add Python to PATH"** را فعال کنید.

### ۲. اطمینان از نصب ماژول `venv`

ماژول `venv` معمولاً همراه با Python نصب می‌شود، اما در برخی توزیع‌های لینوکس (مثل Ubuntu/Debian) باید جداگانه نصب شود.

بررسی نصب بودن `venv`:

```bash
python3 -m venv --help
```

اگر خطا دریافت کردید، آن را نصب کنید:

**Ubuntu / Debian:**
```bash
sudo apt update
sudo apt install python3-venv
```

**Fedora:**
```bash
sudo dnf install python3-libs
```

**Arch Linux:**
```bash
sudo pacman -S python
```

**ویندوز:** معمولاً از قبل همراه Python نصب می‌شود و نیازی به کار اضافه نیست.

---

## نصب و راه‌اندازی

### مرحله ۱: ورود به پوشه پروژه

```bash
cd WooToDo
```

### مرحله ۲: اجرای اسکریپت نصب

بر اساس سیستم‌عامل خود، یکی از دو دستور زیر را اجرا کنید:

**ویندوز:**
```bash
setup.bat
```

**لینوکس / مک:**
```bash
chmod +x setup.sh
./setup.sh
```

این اسکریپت به‌صورت خودکار کارهای زیر را انجام می‌دهد:

- ساخت محیط مجازی (`venv`)
- فعال‌سازی محیط مجازی
- نصب پکیج‌های موردنیاز از `req.txt`
- اجرای Database Migrate
- اجرای پروژه روی پورت `127.0.0.1:8000/`

---

## ساختار پروژه

```
WooToDo/
├── WooToDo/              # پوشه اصلی پروژه
│   ├── WooToDo/          # تنظیمات Django
│   ├── authentication/   # اپ احراز هویت
│   ├── todo/             # اپ مدیریت کارها
│   ├── media/            # فایل‌های آپلودی کاربران
│   ├── static/           # فایل‌های استاتیک
│   ├── manage.py
│   └── db.sqlite3
├── req.txt               # لیست پکیج‌های موردنیاز
├── setup.bat             # اسکریپت نصب برای ویندوز
├── setup.sh              # اسکریپت نصب برای لینوکس
└── README.md
```

---

## رفع مشکلات رایج

| مشکل | راه‌حل |
|------|--------|
| `python: command not found` | Python نصب نیست یا به PATH اضافه نشده است. |
| `No module named venv` | ماژول `python3-venv` را نصب کنید (بخش پیش‌نیازها). |
| `Permission denied` هنگام اجرای `setup.sh` | دستور `chmod +x setup.sh` را اجرا کنید. |
| خطای `port already in use` | سرور را روی پورت دیگری اجرا کنید: `python manage.py runserver 8080` |

---

## اجرای آزمون‌های خودکار

آزمون‌ها با چارچوب داخلی Django (`django.test.TestCase`) نوشته شده‌اند و در فایل `todo/tests.py` قرار دارند. نیازی به نصب ابزار اضافه نیست.

### پیش‌نیازها

- Python (همان نسخه‌ای که پروژه با آن اجرا می‌شود)
- نصب وابستگی‌ها از فایل `req.txt`

در پوشه اصلی پروژه (کنار `req.txt`):

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate

pip install -r req.txt
```

### اجرای همه آزمون‌ها

```bash
cd WooToDo
python manage.py test
```

برای دیدن نام و نتیجه هر آزمون:

```bash
python manage.py test -v 2
```

### اجرای بخشی از آزمون‌ها

```bash
# فقط آزمون‌های اپ todo
python manage.py test todo

# فقط یک کلاس آزمون
python manage.py test todo.tests.TaskListCRUDTests

# فقط یک مورد آزمون (مثال: TC-02)
python manage.py test todo.tests.TaskListCRUDTests.test_TC02_reject_empty_title
```

### نتیجه مورد انتظار

در صورت موفقیت همه آزمون‌ها، خروجی پایان اجرا مشابه زیر است:

```
Ran 12 tests in 0.xxx s

OK
```

اگر آزمونی شکست بخورد، نام آن (مثلاً `test_TC06_reject_title_with_151_characters`) و مقدار مورد انتظار/واقعی نمایش داده می‌شود.

### نکات

- آزمون‌ها روی یک پایگاه داده موقت اجرا می‌شوند که Django خودش می‌سازد و پس از اجرا حذف می‌کند؛ بنابراین فایل `db.sqlite3` و داده‌های واقعی برنامه تغییر نمی‌کنند.
- نیازی به اجرای `migrate` یا روشن بودن سرور (`runserver`) قبل از آزمون نیست.
- نام هر تابع آزمون با شناسه مورد آزمون در سند «موارد آزمون» یکی است (`test_TC01_…` تا `test_TC12_…`).

### فهرست آزمون‌ها

| شناسه | موضوع | تکنیک | نوع |
|-------|-------|--------|------|
| TC-01 | ایجاد وظیفه با عنوان معتبر | EP | مثبت |
| TC-02 | رد عنوان خالی | EP | منفی |
| TC-03 | رد عنوان فقط‌فاصله | EP | منفی |
| TC-04 | پذیرش عنوان ۱۴۹ کاراکتری | BVA | مثبت |
| TC-05 | پذیرش عنوان ۱۵۰ کاراکتری | BVA | مثبت |
| TC-06 | رد عنوان ۱۵۱ کاراکتری | BVA | منفی |
| TC-07 | نمایش فقط وظایف ناتمام | — | مثبت |
| TC-08 | ویرایش عنوان و توضیح | — | مثبت |
| TC-09 | تغییر وضعیت وظیفه | — | مثبت |
| TC-10 | حذف وظیفه | — | مثبت |
| TC-11 | ویرایش با شناسه ناموجود | EP | منفی |
| TC-12 | ماندگاری داده در پایگاه داده | — | مثبت |

---

## لایسنس

این پروژه برای اهداف آموزشی و شخصی توسعه داده شده است.

## اقلام پیکربندی
| قلم | مسیر |
|---|---|
| کد منبع | WooToDo/ |
| ساختار پایگاه داده | WooToDo/*/migrations/ |
| موارد آزمون | WooToDo/todo/tests.py |
| پیکربندی | WooToDo/WooToDo/settings.py، .gitignore |
| وابستگی‌ها | req.txt |
| مستندات | readme.md، docs/ |

خط مبنا: v1.0.0

## اولویت وظایف
هر وظیفه اولویت کم، متوسط یا زیاد دارد (پیش‌فرض: متوسط). پس از ارتقا `python manage.py migrate` را اجرا کنید.
