import os

from flask import Flask

app = Flask(__name__)


@app.route('/')
def index() -> str:
    return 'fake csv provider'


@app.route('/fixture.csv')
def fixture() -> str:
    with open('/Users/shvashisht/Downloads/spi_matches.csv', 'r') as f:
        return f.read()

app.run(debug=True, host="0.0.0.0", port=int(os.environ.get('PORT', 5002)))
