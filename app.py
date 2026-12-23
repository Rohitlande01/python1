from flask import Flask

app = Flask(__name__)

import logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

@app.route("/")
def home():
    return "<h1>2.0.0</h1>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
