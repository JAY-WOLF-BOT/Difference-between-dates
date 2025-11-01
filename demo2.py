from flask import Flask, request, render_template_string
from datetime import datetime

app = Flask(__name__)

# HTML template for input and result
HTML_TEMPLATE = """
<!doctype html>
<title>Date Difference Calculator</title>
<h2>Date Difference Calculator</h2>
<form method="post">
  Start Date: <input type="date" name="start_date" required><br><br>
  End Date: <input type="date" name="end_date" required><br><br>
  <input type="submit" value="Calculate Difference">
</form>
{% if result is not none %}
  <h3>{{ result }}</h3>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def date_difference():
    result = None
    if request.method == "POST":
        try:
            start_date = datetime.strptime(request.form["start_date"], "%Y-%m-%d")
            end_date = datetime.strptime(request.form["end_date"], "%Y-%m-%d")
            delta = abs((end_date - start_date).days)
            result = f"The difference is {delta} day(s)."
        except ValueError:
            result = "Invalid date format. Please use YYYY-MM-DD."
    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(debug=True)