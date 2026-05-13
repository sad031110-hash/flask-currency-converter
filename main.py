from flask import Flask, render_template, request
from project_db import Conversion, Session, init_db
import requests

app = Flask(__name__)

# Ініціалізація БД (створення таблиць)
init_db()

@app.route('/', methods=['GET', 'POST'])
def convert():
    result = None
    to_currency = None
    
    # --- КРОК 1: Отримуємо історію для відображення ---
    # Це спрацює і при GET (перше завантаження), і при POST (після кнопки)
    with Session() as session:
        history = session.query(Conversion).order_by(Conversion.id.desc()).limit(5).all()

    if request.method == 'POST':
        from_currency = request.form['from_currency']
        to_currency = request.form['to_currency']
        amount_str = request.form['amount']
        
        if amount_str:
            amount = float(amount_str)
            try:
                # Отримуємо курси
                response = requests.get('https://api.privatbank.ua/p24api/pubinfo?json&exchange&coursid=5')
                data = response.json()
                rates = {item['ccy']: float(item['sale']) for item in data if item['ccy'] in ['USD', 'EUR']}
                rates['UAH'] = 1.0

                # Рахуємо
                amount_in_uah = amount * rates[from_currency] if from_currency != 'UAH' else amount
                converted_amount = amount_in_uah / rates[to_currency] if to_currency != 'UAH' else amount_in_uah
                result = round(converted_amount, 2)

                # --- КРОК 2: Зберігаємо нову конвертацію ---
                with Session() as session:
                    new_entry = Conversion(
                        from_currency=from_currency,
                        to_currency=to_currency,
                        amount=amount,
                        result=result
                    )
                    session.add(new_entry)
                    session.commit()
                    
                    # Оновлюємо список історії після запису, щоб побачити нову транзакцію одразу
                    history = session.query(Conversion).order_by(Conversion.id.desc()).limit(5).all()

            except Exception as e:
                print(f"Помилка: {e}")
                result = "Помилка"

    # Передаємо history в HTML
    return render_template('index.html', result=result, to_currency=to_currency, history=history)

if __name__ == '__main__':
    app.run(debug=True)