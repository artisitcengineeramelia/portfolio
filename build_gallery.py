import html

IMAGE_BASE_URL = "https://_____/images/"  # Replace with your actual image host URL (or "images/" if stored in your repo)


def get_optimized_image_url(image_ref, width=800):
    if not image_ref:
        return f"{IMAGE_BASE_URL}placeholder.jpg"
    return f"{IMAGE_BASE_URL}{image_ref}?w={width}&auto=format&q=85"


def format_artwork_data(rawtitle, rawprice, rawtags):
    cleantitle = (rawtitle or "Untitled").strip().title()

    try:
        formattedprice = f"{float(rawprice):.2f}"
    except (ValueError, TypeError):
        formattedprice = "0.00"

    if rawtags and rawtags.strip():
        taglist = [tag.strip().lower() for tag in rawtags.split(",") if tag.strip()]
    else:
        taglist = ["none"]

    return {
        "title": cleantitle,
        "price": formattedprice,
        "tags": taglist,
    }


# Your artwork data
raw_art_pieces = [
    {
        "title": " neon sunset over the ocean ",
        "price": 45,
        "tags": "digital art, CYBERPUNK , landscape, watercolor  ",
        "image_file": "neon_sunset.jpg",
    },
    {
        "title": "mountain mist",
        "price": 60,
        "tags": "landscape, ink, traditional",
        "image_file": "mountain_mist.jpg",
    },
]


def build_gallery_html(items):
    cards_html = []

    for art in items:
        clean = format_artwork_data(art.get("title"), art.get("price"), art.get("tags"))
        thumb_url = get_optimized_image_url(art.get("image_file"), width=400)
        full_url = get_optimized_image_url(art.get("image_file"), width=1600)

        tags_markup = "".join(
            f'<span class="tag">{html.escape(tag)}</span>' for tag in clean["tags"]
        )

        card = f"""
        <article class="art-card">
          <a href="{html.escape(full_url)}" target="_blank" rel="noopener noreferrer">
            <img src="{html.escape(thumb_url)}" alt="{html.escape(clean['title'])}" loading="lazy" />
          </a>
          <div class="art-info">
            <div class="art-header">
              <h2>{html.escape(clean['title'])}</h2>
              <span class="price">${clean['price']}</span>
            </div>
            <div class="tags">{tags_markup}</div>
          </div>
        </article>
        """
        cards_html.append(card)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Amelia | Art Gallery</title>
  <style>
    :root {{
      --bg: #0f172a;
      --surface: #1e293b;
      --text: #f8fafc;
      --muted: #cbd5e1;
      --accent: #38bdf8;
      --border: #334155;
    }}

    * {{ box-sizing: border-box; }}

    body {{
      margin: 0;
      font-family: system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }}

    .container {{
      max-width: 960px;
      margin: 0 auto;
      padding: 2.5rem 1.25rem 4rem;
    }}

    header {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      flex-wrap: wrap;
      gap: 1rem;
      margin-bottom: 2rem;
    }}

    header a {{
      color: var(--accent);
      text-decoration: none;
      font-weight: 600;
    }}

    .gallery-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 1.5rem;
    }}

    .art-card {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      overflow: hidden;
      transition: transform 0.2s ease;
    }}

    .art-card:hover {{
      transform: translateY(-4px);
    }}

    .art-card img {{
      width: 100%;
      aspect-ratio: 4 / 3;
      object-fit: cover;
      display: block;
    }}

    .art-info {{
      padding: 1rem 1.25rem 1.25rem;
    }}

    .art-header {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 0.5rem;
      margin-bottom: 0.65rem;
    }}

    .art-header h2 {{
      margin: 0;
      font-size: 1.1rem;
    }}

    .price {{
      color: var(--accent);
      font-weight: 700;
    }}

    .tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 0.4rem;
    }}

    .tag {{
      font-size: 0.75rem;
      padding: 0.2rem 0.55rem;
      border-radius: 999px;
      background: rgba(56, 189, 248, 0.12);
      color: var(--muted);
      border: 1px solid var(--border);
    }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>Art Gallery</h1>
      <a href="index.html">← Back to Portfolio</a>
    </header>
    <main class="gallery-grid">
      {"".join(cards_html)}
    </main>
  </div>
</body>
</html>
"""


if __name__ == "__main__":
    page_html = build_gallery_html(raw_art_pieces)
    with open("gallery.html", "w", encoding="utf-8") as f:
        f.write(page_html)
    print("Generated gallery.html")