from flask import Flask, request
app = Flask(__name__)
SECRET_KEY = "admin123"   # credencial hardcodeada

@app.route('/')
def home():
    return 'App vulnerable - DevSecOps'

@app.route('/hello')
def hello():
    name = request.args.get('name', 'World')
    return f"<h1>Hello, {name}!</h1>"   # XSS reflejado

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
