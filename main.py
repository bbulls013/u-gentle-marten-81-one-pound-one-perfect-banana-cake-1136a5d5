from pathlib import Path

TEXT = """One Pound, One Perfect Banana Cake
Ingredients: 1 lb (454g) flour, 1 lb (454g) soft butter, 1 lb (454g) sugar, 1 lb (454g) eggs, 1 lb (454g) very ripe bananas, skins black and fragrant.
1. Heat oven to 170°C (340°F). Line a 23cm round pan. Mash bananas to glossy purée.
2. Beat butter and sugar 3 min until pale. Beat in eggs one at a time.
3. Stir in banana, fold in flour just until no dry streaks. Scrape into pan, level.
4. Bake 55–65 min until deep golden, top springs back, skewer clean. Cool 15 min in pan. Tender moist crumb, warm banana-butter aroma, ripe banana flavour in every slice.
Variations: A) Marbled cocoa: swirl 2 tbsp cocoa in batter over top for chocolate ribbons. B) Rum-raisin crunch: fold in rum raisins and walnuts for chewy nutty bites.
Tips: Moist crumb — black bananas are wetter, so crumb stays soft for days. Even rise — room-temp butter and eggs; cold batter curdles, bakes lopsided. Banana flavour — mash until liquid; perfume spreads evenly, not in pockets."""

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8", newline="\n")

if __name__ == "__main__":
    main()
