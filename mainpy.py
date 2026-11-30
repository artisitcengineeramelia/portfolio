title = "My Portfolio"
heading = "Hi, I'm Amelia"
bio = "I use found object art and illustrations to beautify the world"

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
</head>
<body>
  <h1>{heading}</h1>
  <p>{bio}</p>
</body>
</html>
"""

with open("mainpage.html", "w", encoding="utf-8") as f:
    f.write(html)