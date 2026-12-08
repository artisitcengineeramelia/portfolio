import html


def format_artwork_data(rawtitle, rawprice, rawtags):
    
    if rawtitle and str(rawtitle).strip() != "":
        title = str(rawtitle).strip().title()
    
    else:
        title = "Untitled"

    formattedprice = f"${float(rawprice):.2f}"

    if formattedprice == "$0.00":
        formattedprice = "No Price Set Yet. Bids Will be Considered."

    taglist = []

    if rawtags and str(rawtags).strip() != "":
        
        splittags = str(rawtags).split(",")
        
        for tag in splittags:
            
            tag = tag.strip().title()
            
            if tag != "":
                taglist.append(tag)
            
            else:
                taglist.append("No Matching Tags Found.")

    if len(taglist) == 0:
        taglist.append("No Matching Tags Found.")

    return {
        "title": title,
        "price": formattedprice,
        "tags": taglist,
    }


def shorten_caption(text, maxwords):
    
    sentences = []
    textsegments = str(text).split(".")

    for sentance in textsegments:
        
        sentance = sentance.strip()
        
        if sentance != "":
            sentences.append(sentance + ".")

    finalcapt = " ".join(sentences).split()

    while len(finalcapt) > maxwords and len(sentences) > 1:
        sentences = sentences[:-1]

    combinedsent = " ".join(sentences)
    words = combinedsent.split()

    while len(words) > maxwords:
        words = words[:-1]

    finalcapt = " ".join(words)

    if finalcapt != "":
        finalcapt = finalcapt.strip(".") + "."

    return finalcapt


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
        font-weight: thick;
        font-style: thick;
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
        padding: 2rem;
      }

      h1 {
        font-size: 9rem;
        color: var(--accent);
        font-weight: thick;
        font-style: thick;
      }

      h2 {
        font-size: 5rem;
        color: var(--accent);
      }

      .price {
        font-size: 2rem;
        font-weight: 500;
        color: var(--accent);
      }

      .caption {
        font-size: 2rem;
        color: var(--accent);
      }

      .tags {
        font-size: 2rem;
        color: var(--accent);
        font-weight: thick;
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
    htmllines.append('  <p><a href="index.html" style="color: var(--accent); font-size: 2rem;">Back to Home</a></p>')

    for piece in artworks:
        
        title = html.escape(str(piece["title"]))
        price = html.escape(str(piece["price"]))
        image = html.escape(str(piece["imgfile"]))

        initialcaption = str(piece.get("caption", ""))
        shortcaption = shorten_caption(initialcaption, 30)                                #I can adjust caption here. Currently 30 words.
        caption = html.escape(shortcaption)

        tagslst = []

        for tag in piece.get("tags"):
            tagslst.append(tag)

        tagstext = ", ".join(tagslst)

        shorttagscaption = shorten_caption("Tags: " + tagstext + ".", 12)                           #Also used shorten function here for good measure. Set to 12 tags(which should be plenty)...
        tags = html.escape(shorttagscaption)

        htmllines.append('  <div class="card">')
        htmllines.append(f"    <h2>{title}</h2>")
        htmllines.append(f'    <img src="images/{image}" alt="{title}" width="300">')
        htmllines.append(f'    <p class="price">Price: {price}</p>')
        if caption != "":
            htmllines.append(f'    <p class="caption">{caption}</p>')
        htmllines.append(f'    <p class="tags">{tags}</p>')
        htmllines.append("  </div>")

    htmllines.append("</body>")
    htmllines.append("</html>")

    return "\n".join(htmllines)


if __name__ == "__main__":

    formattedart = []
    lines = []
    filename = "GalleryInfoSheet - Sheet1.csv"

    try:
        with open(filename, "r") as csv:
            lines = csv.read().splitlines()
    except FileNotFoundError:
        print("CSV File Not Found. Make Sure CSV File is in Folder.")

    if lines:
        for line in lines[1:]:

            if line.strip() != "":

                cats = []
                currentcats = []

                inquotes = False

                for char in line:
                
                    if char == '"':
                        inquotes = not inquotes
                
                    elif char == "," and not inquotes:
                        cats.append("".join(currentcats).strip())
                        currentcats = []
                
                    else:
                        currentcats.append(char)

                cats.append("".join(currentcats).strip())

                if len(cats) > 0:
                    title = cats[0]
                else: 
                    title = ""

                if len(cats) > 1:
                    price = cats[1]
                else: 
                    price = ""
            
                if len(cats) > 2:
                    tags = cats[2]
                else: 
                    tags = ""

                if len(cats) > 3:
                    filename = cats[3]
                else: 
                    filename = ""

                if len(cats) > 4:
                    caption = cats[4]
                else: 
                    caption = ""

                formattedpiece = format_artwork_data(title, price, tags)
                formattedpiece["imgfile"] = filename
                formattedpiece["caption"] = caption

                formattedart.append(formattedpiece)

    webpagecontent = build_gallery_html(formattedart)

    with open("gallery.html", "w") as outputfile:
        outputfile.write(webpagecontent)
