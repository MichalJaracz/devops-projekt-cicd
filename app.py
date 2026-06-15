from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello from AKS! Aplikacja w Pythonie dziala!"

if __name__ == '__main__':
    # Flask wewnątrz kontenera musi działać na adresie 0.0.0.0 i porcie 5000
    app.run(host='0.0.0.0', port=5000)