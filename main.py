import os

ENTRY = """BLACK-SKIN FIVE-POUND BANANA CAKE
1 lb (454 g) each flour, soft butter, sugar, eggs (~8), bananas left till skins blackened, flesh smelling of rum; +2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
1. Oven 325°F/165°C; grease+flour 10-inch tube pan.
2. Beat butter+sugar 3 min, pale/fluffy; eggs in singly, then vanilla.
3. Mash bananas coarse (pea lumps); whisk flour, baking powder, salt.
4. Fold flour in 3 additions, alternating banana; stop at last streak.
5. Level; bake 75–85 min till deep-gold, springy, skewer shows moist crumbs not wet batter (205°F/96°C).
6. Cool 15 min in pan, turn out, wrap warm; slice tomorrow: custardy crumb, caramel edges.
Variations: (a) brown butter, cool, fold 150 g toasted pecans+1 tsp cinnamon. (b) fold 100 g dried coconut+zest of 2 limes; lime/icing-sugar glaze.
Tips: moist—pull at moist crumbs, residual heat finishes it; even rise—room-temp butter/eggs emulsify, not curdle; banana—black skins: starch turned sugar, aroma; yellow tastes merely sweet."""

# Gate: ENTRY must stay within 1000 characters.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
