# Currency Pro — Flask Converter

### Про розробника / About Me
I'm a 9th-grade student and an aspiring Python Developer currently leveling up at **GoITeens**. I’m all about the "creative flow" of coding — I love building logic from scratch and seeing it work in real-time. For me, it's about the vibe of creation and the precision of the result.

### Tech Stack in this project:
*   **Backend:** Python & Flask
*   **Database:** PostgreSQL with SQLAlchemy
*   **API:** Real-time exchange rates via PrivatBank API
*   **Frontend:** Modern UI with CSS Glassmorphism

---

## Як запустити проект / How to run

1. **Клонуйте репозиторій / Clone the repository:**
`git clone https://github.com/sad031110-hash/flask-currency-converter.git`

2. **Створіть віртуальне оточення / Create a virtual environment:**
`python -m venv venv`

3. **Активуйте його / Activate the virtual environment:**
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. **Встановіть необхідні залежності / Install the required dependencies:**
`pip install flask requests sqlalchemy psycopg2-binary`

5. **Налаштуйте базу даних / Configure the database:**
Створіть базу даних "web_convertor" у PostgreSQL та вкажіть ваші параметри підключення у файлі project_db.py.
Create a "web_convertor" database in PostgreSQL and specify your connection parameters in the project_db.py file.

6. **Запустіть додаток / Run the application:**
`python main.py`
