from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    name = ""
    if request.method == "POST":
        name = request.form.get("name")
    return render_template_string("""
        <h2>SaaS Application</h2>
        <form method="POST">
            Enter Name: <input type="text" name="name">
            <input type="submit">
        </form>
        <h3>Hello {{name}}</h3>
    """, name=name)

if __name__ == "__main__":
    app.run()