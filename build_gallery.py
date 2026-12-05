import html



def format_artwork_data(rawtitle, rawprice, rawtags):
    
    if rawtitle is not None and rawtitle.strip() != "":
        cleantitle = rawtitle.strip().title()
    else:
        cleantitle = "Untitled"

    formattedprice = f"{float(rawprice):.2f}"

    taglist = []

    if rawtags is not None and rawtags.strip() != "":
        raw_parts = rawtags.split(",")
        for part in raw_parts:
            clean_tag = part.strip().lower()
            if clean_tag != "":
                taglist.append(clean_tag)

    if len(taglist) == 0:
        taglist.append("none")

    return {
        "title": cleantitle,
        "price": formattedprice,
        "tags": taglist,
    }



def shorten_caption(text, maxwords):
    
    sentences = []
    textparts = text.split(".")

    for part in textparts:
        
        part = part.strip()
        
        if part != "":
            sentences.append(part + ".")

    while len(" ".join(sentences).split()) > maxwords and len(sentences) > 1:
        sentences = sentences[:-1]

    combined = " ".join(sentences)
    words = combined.split()

    while len(words) > maxwords:
        words = words[:-1]

    result = " ".join(words)

    if result != "" and not result.endswith((".", "!", "?")):
        result = result + "."

    return result



def build_gallery_html(artworks):
    htmllines = []

    htmllines.append("<!DOCTYPE html>")
    htmllines.append('<html lang="en">')
    htmllines.append("<head>")
    htmllines.append('  <meta charset="UTF-8">')
    htmllines.append("  <title>Amelia Brown's | Art Gallery</title>")
    htmllines.append("<style>")
    htmllines.append("""
      @font-face {
        font-family: "MyPortfolioFont";
        src: url("fonts/Myportfoliofont-Regular.ttf") format("truetype");
        font-weight: normal;
        font-style: normal;
        font-display: swap;
      }

      :root {
        --bg: #FEFAF3;
        --surface: #F6E2E9;
        --text: #84A282;
        --muted: #B8CFB3;
        --accent: #84A282;
        --border: #F6E2E9;
      }

      body {
        margin: 0;
        font-family: "MyPortfolioFont", system-ui, sans-serif;
        font-size: 16px;
        background: var(--bg);
        color: var(--text);
        line-height: 1.5;
      }

      h1 {
        font-size: 2rem;
        color: var(--accent);
      }

      h2 {
        font-size: 1.25rem;
        color: var(--accent);
      }

      .price {
        font-size: 1rem;
        font-weight: 700;
        color: var(--accent);
      }

      .tags {
        font-size: 0.9rem;
        color: var(--muted);
      }

      .card {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: 10px;
        padding: 1rem;
        margin-bottom: 1.25rem;
      }
    """)
    htmllines.append("</style>")
    htmllines.append("</head>")
    htmllines.append("<body>")
    htmllines.append("  <h1>My Art Gallery</h1>")
    htmllines.append('  <p><a href="index.html">Back to Home</a></p>')

    for piece in artworks:
        title = html.escape(str(piece["title"]))
        price = html.escape(str(piece["price"]))
        image = html.escape(str(piece["imgfile"]))

        tagstext = ", ".join(str(t) for t in piece.get("tags", []))
        shorttagscaption = shorten_caption("Tags: " + tagstext + ".", 12)
        tags = html.escape(shorttagscaption)

        htmllines.append('  <div class="card">')
        htmllines.append(f"    <h2>{title}</h2>")
        htmllines.append(f'    <img src="images/{image}" alt="{title}" width="300">')
        htmllines.append(f'    <p class="price">Price: ${price}</p>')
        htmllines.append(f'    <p class="tags">{tags}</p>')
        htmllines.append("  </div>")

    htmllines.append("</body>")
    htmllines.append("</html>")

    return "\n".join(htmllines)



if __name__ == "__main__":
    
    raw_art = [
        
        {
            "title": "Cloud",
            "price": 5,
            "tags": "carved art, B&W ",
            "imgfile": "Cloudstamp.png",
        },
        {
            "title": "Canyonlands",
            "price": 16,
            "tags": "landscape, ink, paper, layered",
            "imgfile": "Canyons.png",
        },
    ]

    formattedart = []

    for raw in raw_art:
        
        formattedpiece = format_artwork_data(
            raw["title"],
            raw["price"],
            raw["tags"],
        )

        formattedpiece["imgfile"] = raw["imgfile"]
        formattedart.append(formattedpiece)

    
    pagecontent = build_gallery_html(formattedart)

    outputfile = open("gallery.html", "w")
    outputfile.write(pagecontent)
