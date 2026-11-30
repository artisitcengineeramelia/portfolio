from flask import Flask, render_template_string

app = Flask(__name__)

PAGE_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>My Portfolio</title>
  <style>
    .btn {
      display: inline-block;
      padding: 10px 20px;
      background: #111827;
      color: #fff;
      text-decoration: none;
      border-radius: 8px;
      font-family: sans-serif;
    }
    .btn:hover { background: #374151; }
  </style>
</head>
<body>
  {% macro button(text, url="#") -%}
    <a class="btn" href="{{ url }}">{{ text }}</a>
  {%- endmacro %}

  <h1>Projects</h1>
  {{ button("Project 1", "/projects/1") }}
  {{ button("GitHub Profile", "https://github.com") }}
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE_TEMPLATE)

if __name__ == "__main__":
    app.run(debug=True)