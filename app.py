from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = ""
    if request.method == "POST":
        try:
            n1 = float(request.form["num1"])
            n2 = float(request.form["num2"])
            operacao = request.form["operador"]

            if operacao == "+":
                resultado = n1 + n2
            elif operacao == "-":
                resultado = n1 - n2
            elif operacao == "*":
                resultado = n1 * n2
            elif operacao == "/":
                if n2 != 0:
                    resultado = n1 / n2
                else:
                    resultado = "Erro: Divisão por zero"
        except:
            resultado = "Erro: Entrada inválida"

    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)