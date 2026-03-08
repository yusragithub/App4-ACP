from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/count", methods=["POST"])
def count_vowels():
    text = request.form.get("text")
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return render_template("result.html", text=text, count=count)

if __name__ == "__main__":
    app.run(debug=True)