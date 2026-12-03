from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello():
    return 'AI Alchemy - GCP Cloud Run Staging'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
