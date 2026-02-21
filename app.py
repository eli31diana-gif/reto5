from flask import Flask, Response

app = Flask(__name__)

@app.route('/metrics')
def metrics():
    data = """# HELP flake_rate Flaky test rate
# TYPE flake_rate gauge
flake_rate 0.08
"""
    return Response(
        data,
        mimetype="text/plain; version=0.0.4; charset=utf-8"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)