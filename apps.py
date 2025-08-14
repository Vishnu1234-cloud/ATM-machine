from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Needed for session

class ATM:
    def __init__(self, balance, name, account_number):
        self.balance = balance
        self.pin = '1325'
        self.name = name
        self.account_number = account_number

    def authenticate(self, entered_pin):
        return entered_pin == self.pin

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"₹{amount:.2f} deposited successfully."
        else:
            return "Invalid deposit amount."

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            return f"₹{amount:.2f} withdrawn successfully."
        else:
            return "Insufficient balance or invalid amount."

    def check_balance(self):
        return f"Current Balance: ₹{self.balance:.2f}"

# Create an instance of ATM
atm_user = ATM(500000, "Vishnu", "12345678")

@app.route('/', methods=['GET', 'POST'])
def atm():
    error = None
    message = None

    if 'authenticated' not in session:
        session['authenticated'] = False

    if request.method == 'POST':
        if not session['authenticated']:
            # Handling PIN login
            pin = request.form.get('pin')
            if atm_user.authenticate(pin):
                session['authenticated'] = True
                return redirect(url_for('atm'))
            else:
                error = "Incorrect PIN. Access Denied."
        else:
            # Handling ATM actions
            action = request.form.get('action')
            amount_str = request.form.get('amount')

            if action == 'deposit':
                try:
                    amount = float(amount_str)
                    message = atm_user.deposit(amount)
                except:
                    error = "Please enter a valid amount for deposit."
            elif action == 'withdraw':
                try:
                    amount = float(amount_str)
                    message = atm_user.withdraw(amount)
                except:
                    error = "Please enter a valid amount for withdrawal."
            elif action == 'balance':
                message = atm_user.check_balance()
            elif action == 'exit':
                session['authenticated'] = False
                return redirect(url_for('atm'))

    return render_template('atm.html', error=error, message=message)

if __name__ == '__main__':
    app.run(debug=True)
