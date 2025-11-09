from flask import Flask

app = Flask(__name__)

@app.route('/dollar/inr/<int:value>')
def home(value):
    inr = value * 88
    return {
        'from': 'Dollar',
        'to': 'INR',
        'amount': value,
        'result': inr
    }

if __name__ == '__main__':
    app.run(debug=True)