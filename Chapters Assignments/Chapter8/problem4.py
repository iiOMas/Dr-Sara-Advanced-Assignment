from flask import Flask

app = Flask(__name__)

@app.route('/hello')
def hello():
    return "Hello, Advanced Python!"

if __name__ == '__main__':
    # app.run(debug=True)
    print("Flask application started on http://127.0.0.1:5000/")