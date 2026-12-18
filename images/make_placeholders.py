from pathlib import Path

items = {
    "tilapia": ("#1c1917", "#d4af37", "Tilapia & Plantain"),
    "jollof": ("#271712", "#f59e0b", "Smoky Jollof Bowl"),
    "cassava": ("#142119", "#84cc16", "Cassava Leaf Stew"),
    "wings": ("#291212", "#fb7185", "Ginger-Chili Wings"),
    "plantain": ("#261d0c", "#fbbf24", "Plantain Bites"),
    "hibiscus": ("#260d18", "#f43f5e", "Hibiscus Fizz"),
    "mango": ("#291d09", "#facc15", "Mango Velvet"),
    "tart": ("#1f1812", "#e8cf7d", "Coconut Tart"),
}

out = Path("images")
for slug, (bg, accent, label) in items.items():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="540" viewBox="0 0 900 540">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{bg}"/>
      <stop offset="100%" stop-color="#09090b"/>
    </linearGradient>
  </defs>
  <rect width="900" height="540" fill="url(#g)"/>
  <circle cx="740" cy="110" r="190" fill="{accent}" opacity="0.12"/>
  <rect x="44" y="44" width="812" height="452" rx="28" fill="none" stroke="{accent}" stroke-opacity="0.35" stroke-width="2"/>
  <text x="84" y="405" fill="#fafafa" font-family="Georgia, serif" font-size="44" font-weight="600">{label}</text>
  <text x="84" y="452" fill="{accent}" font-family="sans-serif" font-size="18" letter-spacing="4">QUICKDISH • LOCAL ASSET</text>
</svg>
'''
    (out / f"{slug}.svg").write_text(svg, encoding="utf-8")
print("Generated 8 local SVG menu cards in images/")
