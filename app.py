from flask import Flask, render_template

# static_folder="assets" faz o Flask entregar as imagens da pasta assets
app = Flask(__name__, static_folder="assets", static_url_path="/assets")


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)