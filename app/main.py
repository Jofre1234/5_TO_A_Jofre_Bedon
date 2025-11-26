from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json.get("text", "")
    # IA SIMPLE: Si encuentra "hola", responde "Hola, humano"
    if "hola" in data.lower():
        return jsonify({"response": "Hola, humano inteligente!"})
    return jsonify({"response": "No entiendo tu mensaje"})

@app.route("/")
def index():
    return "API de IA funcionando correctamente"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
