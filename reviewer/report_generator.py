from pathlib import Path
import markdown
import webbrowser

REPORT_DIR = Path("reports")
REPORT_DIR.mkdir(exist_ok=True)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>

<head>

<meta charset="UTF-8">

<title>AI Code Review</title>

<style>

body{
    background:#111827;
    color:white;
    font-family:Segoe UI;
    margin:auto;
    max-width:1100px;
    padding:40px;
}

.container{
    background:#1f2937;
    padding:35px;
    border-radius:15px;
}

.card{
    background:#374151;
    padding:15px;
    border-radius:10px;
    margin-bottom:15px;
}

.metric{
    font-size:28px;
    color:#60a5fa;
    font-weight:bold;
}

h1{
    color:#60a5fa;
}

h2{
    border-left:5px solid #3b82f6;
    padding-left:12px;
    margin-top:35px;
}

ul{
    line-height:1.8;
}

pre{
    background:#111827;
    padding:15px;
    border-radius:10px;
    overflow:auto;
}

</style>

</head>

<body>

<div class="container">

__CONTENT__

</div>

</body>

</html>
"""


def save_html_report(review):

    strengths = "".join(
        f"<li>{item}</li>" for item in review["strengths"]
    )

    weaknesses = "".join(
        f"<li>{item}</li>" for item in review["weaknesses"]
    )

    recommendations = "".join(
        f"<li>{item}</li>" for item in review["recommendations"]
    )

    detailed_review = markdown.markdown(review["review"])

    content = f"""
<h1>🤖 AI Code Review Report</h1>

<div class="card">
<h2>Overall Score</h2>
<div class="metric">{review["overall_score"]}/10</div>
</div>

<div class="card">
<b>🐞 Bugs:</b> {review["bugs"]}<br>
<b>🔒 Security:</b> {review["security"]}/10<br>
<b>⚡ Performance:</b> {review["performance"]}/10<br>
<b>🛠 Maintainability:</b> {review["maintainability"]}/10<br>
<b>📖 Readability:</b> {review["readability"]}/10
</div>

<h2>Summary</h2>

<p>{review["summary"]}</p>

<h2>Strengths</h2>

<ul>

{strengths}

</ul>

<h2>Weaknesses</h2>

<ul>

{weaknesses}

</ul>

<h2>Recommendations</h2>

<ul>

{recommendations}

</ul>

<h2>Detailed Review</h2>

{detailed_review}
"""

    html = HTML_TEMPLATE.replace("__CONTENT__", content)

    report = REPORT_DIR / "review.html"

    report.write_text(
        html,
        encoding="utf-8"
    )

    return report


def open_report(path):
    webbrowser.open(path.resolve().as_uri())