from flask import Flask, request, redirect

app = Flask(__name__)

items = [
    {"type": "Lost", "name": "ID Card", "place": "Canteen", "contact": "98765"},
    {"type": "Found", "name": "Umbrella", "place": "Library", "contact": "87654"},
]

style = """
<style>
body { font-family: Arial; text-align: center; margin: 0; padding: 30px;
background: linear-gradient(135deg, #e3f2fd, #bbdefb); min-height: 100vh; }
h1 { color: #0d47a1; font-size: 42px; }
a { background: #1565c0; color: white; padding: 10px 20px; border-radius: 20px;
text-decoration: none; font-weight: bold; margin: 5px; display: inline-block; }
.card { background: white; width: 320px; margin: 15px auto; padding: 15px;
border-radius: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); }
input { padding: 10px; border: 2px solid #bbdefb; border-radius: 15px; width: 220px; }
button { background: #42a5f5; color: white; border: none; padding: 10px 20px;
border-radius: 15px; font-weight: bold; cursor: pointer; }
.lost { color: #c62828; font-weight: bold; }
.found { color: #2e7d32; font-weight: bold; }
</style>
"""

@app.route("/")
def home():
    html = style + "<h1>🎓 XYZ collage-Campus Found</h1>"
    html += '<a href="/lost">Report Lost</a> <a href="/found">Report Found</a><br><br>'
    search = request.args.get("search", "")
    html += '<form><input name="search" placeholder="Search item"> <button>Search</button></form>'
    for item in items:
        if search.lower() in item["name"].lower():
            color = "lost" if item["type"] == "Lost" else "found"
            html += f'<div class="card"><span class="{color}">{item["type"]}</span><h3>{item["name"]}</h3><p>📍 {item["place"]}</p><p>📞 {item["contact"]}</p></div>'
    return html

@app.route("/lost", methods=["GET", "POST"])
def lost():
    if request.method == "POST":
        items.append({"type": "Lost", "name": request.form["name"], "place": request.form["place"], "contact": request.form["contact"]})
        return redirect("/")
    return style + '''<h1>Report Lost Item</h1><div class="card"><form method="post">
    <input name="name" placeholder="Item Name"><br><br>
    <input name="place" placeholder="Place"><br><br>
    <input name="contact" placeholder="Contact"><br><br>
    <button>Submit</button></form></div><a href="/">Back Home</a>'''

@app.route("/found", methods=["GET", "POST"])
def found():
    if request.method == "POST":
        items.append({"type": "Found", "name": request.form["name"], "place": request.form["place"], "contact": request.form["contact"]})
        return redirect("/")
    return style + '''<h1>Report Found Item</h1><div class="card"><form method="post">
    <input name="name" placeholder="Item Name"><br><br>
    <input name="place" placeholder="Place"><br><br>
    <input name="contact" placeholder="Contact"><br><br>
    <button>Submit</button></form></div><a href="/">Back Home</a>'''

app.run(debug=True)