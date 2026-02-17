#----------------------------------------------------------------------------
# Créé par : Miralles Nicola
# Classe : TF
# Date de création : 04/04/2025
# version ='1.0'
# --------------------------------------------------------------------------


from flask import Flask, render_template, request
from datetime import datetime
import requests
import matplotlib.pyplot as plt
from PIL import Image


app = Flask(__name__)

ville = "Evian-les-bains"
url = "http://www.prevision-meteo.ch/services/json/" + ville
reponse = requests.get(url)
dico_reponse = reponse.json()

temperature = dico_reponse["current_condition"]["tmp"]
condition = dico_reponse["current_condition"]["condition"]
image = dico_reponse["current_condition"]["icon"]
date_formate = datetime.now().strftime('%d/%m/%Y')

@app.route("/")
def index():
    return render_template("index.html", name="Nicola")


@app.route("/page_meteo", methods=["GET", "POST"])
def meteo():
    if request.method == "POST":
        ville = request.form.get("ville", "Evian-les-bains")
    else:
        ville = "Evian-les-bains" 

    return render_template("page_meteo.html",
                           ville=ville,
                           cond=condition,
                           tmp=temperature,
                           texte_date=date_formate,
                           image=image)

if __name__ == "__main__":
    app.run()

