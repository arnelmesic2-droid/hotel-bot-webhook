from flask import Flask, request, jsonify
from datetime import datetime
import re

app = Flask(__name__)

def pretvori_datum(datum):
    # Pretvori sve što stigne u tekst
    if isinstance(datum, list):
        datum = datum[0] if datum else ""

    datum = str(datum).lower().strip()
    datum = datum.replace(".", " ")

    mjeseci = {
        "januar": 1, "januara": 1,
        "februar": 2, "februara": 2,
        "mart": 3, "marta": 3,
        "april": 4, "aprila": 4,
        "maj": 5, "maja": 5,
        "juni": 6, "juna": 6,
        "jun": 6,
        "jul": 7, "jula": 7,
        "august": 8, "augusta": 8,
        "septembar": 9, "septembra": 9,
        "oktobar": 10, "oktobra": 10,
        "novembar": 11, "novembra": 11,
        "decembar": 12, "decembra": 12
    }

    # Traži broj dana
    broj = re.search(r"\d{1,2}", datum)

    if not broj:
        raise ValueError("Nema dana")

    dan = int(broj.group())

    # Traži mjesec u tekstu
    mjesec = None

    for naziv, broj_mjeseca in mjeseci.items():
        if naziv in datum:
            mjesec = broj_mjeseca
            break

    if mjesec is None:
        raise ValueError("Nema mjeseca")

    godina = 2026

    return datetime(godina, mjesec, dan)


@app.route("/", methods=["POST"])
def webhook():
    req = request.get_json()
    params = req["queryResult"]["parameters"]

    tip_sobe = str(params.get("tip_sobe", "")).lower().strip()
    broj_osoba = int(float(params.get("broj_osoba", 1)))

    datum_dolaska = params.get("datum_dolaska", "")
    datum_odlaska = params.get("datum_odlaska", "")

    if tip_sobe == "jednokrevetna":
        cijena = 50
    elif tip_sobe == "dvokrevetna":
        cijena = 80
    elif tip_sobe == "apartman":
        cijena = 120
    else:
        cijena = 60

    try:
        dolazak = pretvori_datum(datum_dolaska)
        odlazak = pretvori_datum(datum_odlaska)

        broj_nocenja = (odlazak - dolazak).days

        if broj_nocenja <= 0:
            return jsonify({
                "fulfillmentText":
                "Datum odlaska mora biti poslije datuma dolaska."
            })

        ukupno = cijena * broj_nocenja

        return jsonify({
            "fulfillmentText":
            f"Rezervacija traje {broj_nocenja} noćenja. "
            f"Ukupna cijena rezervacije iznosi {ukupno} KM."
        })

    except Exception:
        return jsonify({
            "fulfillmentText":
            "Nisam mogao prepoznati datume. Unesite ih npr. 10 septembar i 15 septembar."
        })


@app.route("/", methods=["GET"])
def home():
    return "Hotel Bot webhook radi."


if __name__ == "__main__":
    app.run()
