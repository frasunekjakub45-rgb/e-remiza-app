import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Pamięć serwera na ostatni alarm
dane_alarmu = {
    "zdarzenie": "Brak aktywnych alarmów",
    "adres": "---",
    "jednostki": [],
    "czas": "--:--"
}

@app.route('/')
def index():
    return render_template('index.html', alarm=dane_alarmu)

@app.route('/alarm', methods=['POST'])
def odbierz_alarm():
    global dane_alarmu
    data = request.json
    dane_alarmu = {
        "zdarzenie": data.get("alarm", "Nieokreślone"),
        "adres": data.get("lokalizacja", "Brak adresu"),
        "jednostki": data.get("jednostki", []),
        "czas": data.get("czas", "--:--")
    }
    return jsonify({"status": "received"}), 200

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)