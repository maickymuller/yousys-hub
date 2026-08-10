from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

tickets = []


@app.route("/")
def home():
    return {"status": "YouSys Hub API online"}


@app.route("/ticket", methods=["POST"])
def create_ticket():
    data = request.json

    ticket = {
        "id": len(tickets) + 1,
        "title": data.get("title"),
        "description": data.get("description")
    }

    tickets.append(ticket)

    return jsonify(ticket)


@app.route("/tickets", methods=["GET"])
def get_tickets():
    return jsonify(tickets)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
