import os
import time

from flask import Flask

app = Flask(__name__)
START = time.time()

# liveness チェック用のファイル
with open("/tmp/alive", "w") as f:
    f.write("alive\n")


def read_file(path):
    try:
        with open(path) as f:
            return f.read().strip()
    except OSError:
        return "none"


@app.route("/")
def index():
    return "shop is open\n"


@app.route("/health")
def health():
    return "ok\n"


@app.route("/ready")
def ready():
    if time.time() - START < 5:
        return "starting\n", 503
    return "ready\n"


@app.route("/config")
def config():
    user = os.environ.get("DB_USER", "none")
    password = "set" if os.environ.get("DB_PASS") else "none"
    tax = os.environ.get("SHOP_TAX", "none")
    currency = os.environ.get("SHOP_CURRENCY", "none")
    key = read_file("/etc/shop/api.key")
    return f"user={user} pass={password} tax={tax} currency={currency}\napi-key={key}\n"


if __name__ == "__main__":
    # このアプリはポート 5000 で待ち受けます
    app.run(host="0.0.0.0", port=5000)
