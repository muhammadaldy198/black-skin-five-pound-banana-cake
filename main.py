import os

ENTRY = """BLACK-SKIN FIVE-POUND BANANA CAKE
1 lb (454 g) each plain flour, unsalted butter, caster sugar, shelled eggs (~8), peeled black-skinned bananas, rum-scented; +2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
1. Oven 325°F/165°C; butter+line two 9x5-in loaf pans.
2. Beat butter+sugar 3 min, ivory/billowy; eggs in singly; vanilla.
3. Mash bananas (pea lumps); sift flour, baking powder, salt.
4. Fold flour in 3 additions, alternating banana, till streak-free.
5. Divide, level; bake 60–70 min, amber, centres spring, edges pull away, skewer=moist crumbs, not wet batter (205°F/96°C).
6. Rest 15 min, unmould, wrap; slice tomorrow: custardy crumb, caramel edges, banana throughout.
Variations: (a) brown butter+150 g pecans+1 tsp cinnamon. (b) fold 100 g coconut+zest of 2 limes; lime glaze.
Tips: moist—pull at moist crumbs, carryover finishes; even rise—room-temp butter/eggs emulsify, cold eggs curdle; banana—roast in skins 15 min till black, sugars/aroma concentrate; yellow is merely sweet."""

# Gate: ENTRY must stay within 1000 characters.
# K1/K2 precision: named ingredients, lined pan, doneness signs.
# K5: active banana tip (roast in skins) with reason.
# K2: unambiguous beginner signs at every step.
# Final lane: two lined loaf pans, vivid crumb.
# K1: plain flour and caster sugar named explicitly.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
