from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    light_on = False
    if request.method == "POST":
        light_on = True
    return render_template("home.html", light_on=light_on)


@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    result = None
    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"]) / 100
            bmi_value = round(weight / (height ** 2), 2)
            result = f"Ваш ИМТ: {bmi_value}"
        except:
            result = "Ошибка ввода данных"
    return render_template("bmi.html", result=result)


@app.route("/convert", methods=["GET", "POST"])
def convert():
    result = None
    if request.method == "POST":
        try:
            number = int(request.form["number"])
            base = request.form["base"]
            if base == "bin":
                result = f"Двоичная: {bin(number)[2:]}"
            elif base == "oct":
                result = f"Восьмеричная: {oct(number)[2:]}"
            elif base == "hex":
                result = f"Шестнадцатеричная: {hex(number)[2:]}"
        except:
            result = "Ошибка ввода"
    return render_template("convert.html", result=result)


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run()