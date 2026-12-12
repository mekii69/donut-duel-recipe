import os

RECIPE = """GLAZED VANILLA YEAST DOUGHNUTS (12)

INGREDIENTS: 400g bread flour, 7g instant yeast, 50g caster sugar, 1 tsp fine salt, 180ml whole milk (38C), 2 large eggs (room temperature), 60g soft unsalted butter, 1 tsp vanilla extract, 1L neutral oil for frying. Glaze: 150g icing sugar, 3 tbsp whole milk, 1 tsp vanilla extract, pinch of salt.

METHOD: 1. Whisk flour, yeast, sugar and salt. Add warm milk, eggs and vanilla; mix 5 minutes until shaggy. 2. Knead in butter, a little at a time, 8 minutes until smooth and elastic. 3. Cover; prove 60-75 minutes in a warm place until doubled. 4. Roll to 1.5cm thick on floured surface. Cut 12 rings (8cm cutter, 3cm hole); re-roll scraps once. 5. Prove on floured trays 30 minutes until puffy. 6. Heat oil to 175C. Fry 3 at a time, 60-75 seconds per side, until deep golden. Drain on a wire rack 5 minutes. 7. Whisk glaze ingredients until smooth. Dip each warm doughnut top-side down, let excess drip, set 15 minutes before serving."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")

if __name__ == "__main__":
    main()
