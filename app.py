from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["POST"])
def webhook():
    req = request.get_json()
    params = req["queryResult"]["parameters"]

    tip_sobe = params.get("tip_sobe", "")
    broj_osoba = int(params.get("broj_osoba", 1))

    if tip_sobe.lower() == "jednokrevetna":
        cijena = 50
    elif tip_sobe.lower() == "dvokrevetna":
        cijena = 80
    elif tip_sobe.lower() == "apartman":
        cijena = 120
    else:
        cijena = 60

    ukupno = cijena * broj_osoba

    return jsonify({
        "fulfillmentText":
        f"Ukupna cijena rezervacije iznosi {ukupno} KM."
    })

@app.route("/", methods=["GET"])
def home():
    return "Hotel Bot webhook radi."

if __name__ == "__main__":
    app.run()
