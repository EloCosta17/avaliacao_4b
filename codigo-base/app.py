from flask import Flask, render_template, request

from dados import faixas
from radio import minutos_restantes, registrar

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def painel():
    aviso = None
    minutos = minutos_restantes(faixas)
    registrada = registrar(faixas, texto)
    if request.method == "POST":
        codigo = codigo.request.form()

        aviso = "pendente"

    return render_template("painel.html", faixas=faixas, minutos=minutos, aviso=aviso, registrada=registrada)


if __name__ == "__main__":
    app.run()
