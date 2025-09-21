# app.py
from flask import Flask, render_template_string
import pandas as pd

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<title>Email Summaries</title>
<h1>Email Summaries</h1>
<table border=1>
<tr><th>From</th><th>Subject</th><th>Summary</th><th>Deadlines</th></tr>
{% for r in rows %}
<tr>
  <td>{{ r['from'] }}</td>
  <td>{{ r['subject'] }}</td>
  <td>{{ r['summary'] }}</td>
  <td>{% for d in r['deadlines'] %}<div>{{ d }}</div>{% endfor %}</td>
</tr>
{% endfor %}
</table>
"""

@app.route("/")
def index():
    try:
        df = pd.read_csv("email_summaries.csv")
        rows = df.to_dict(orient="records")
    except FileNotFoundError:
        rows = []
    return render_template_string(TEMPLATE, rows=rows)

if __name__ == "__main__":
    app.run(debug=True, port=5001)
