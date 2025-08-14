from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'atm_secret_key'  # Required for session

class ATM:
    def __init__(self, balance, name, account_number):
        self.balance = balance
        self.pin = '1325'
        self.name = name
        self.account_number = account_number

    def authenticate(self, pin):
        return pin == self.pin

    def deposit(self, amount):
        self.balance += amount
        return f"Deposit of ₹{amount:.2f} successful."

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"Withdrawal of ₹{amount:.2f} successful."
        else:
            return "Insufficient balance."

    def check_balance(self):
        return f"Your current balance is ₹{self.balance:.2f}."

atm = ATM(50000, "Vishnu", "12345678")

@app.route('/', methods=['GET', 'POST'])
def login():
    if session.get('card_blocked'):
        return render_template('login.html', blocked=True)

    if request.method == 'POST':
        pin = request.form['pin']

        if atm.authenticate(pin):
            session['authenticated'] = True
            session['attempts'] = 0  # Reset attempts on success
            return redirect(url_for('menu'))
        else:
            session['attempts'] = session.get('attempts', 0) + 1
            if session['attempts'] >= 3:
                session['card_blocked'] = True
                return render_template('login.html', blocked=True)
            else:
                return render_template('login.html', error="Incorrect PIN", attempts=session['attempts'])

    return render_template('login.html')


@app.route('/menu')
def menu():
    if not session.get('authenticated'):
        return redirect(url_for('login'))
    return render_template('menu.html')


@app.route('/deposit', methods=['POST'])
def deposit():
    amount = float(request.form['amount'])
    message = atm.deposit(amount)
    return render_template('message.html', message=message)


@app.route('/withdraw', methods=['POST'])
def withdraw():
    amount = float(request.form['amount'])
    message = atm.withdraw(amount)
    return render_template('message.html', message=message)


@app.route('/balance')
def balance():
    message = atm.check_balance()
    return render_template('message.html', message=message)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/reset')
def reset():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
