#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes the complete recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Deterministic output.
"""

import os
import sys

RECIPE = """THE 1 KG HIGH-PROTEIN DONUT
Bakery-Soft, Pillowy Rings with a Crackling Glaze
=================================================

One kilo of high-protein flour becomes 40 golden donuts, each about 47 g of
dough before frying: crisp-edged on the outside, cloud-soft and steamy inside,
smelling of warm butter, vanilla and toasted milk. Bite through the thin
crackling glaze and the crumb gives way like a pillow -- airy, stretchy,
faintly sweet, still warm enough that the chocolate ganache melts on your
tongue. This is the donut a bakery window sells out of by 9 a.m. -- and every
number below is exact, so a first timer can make it on the first try.

YIELD
------
40 donuts (about 47 g dough each) + 40 donut holes.
Total dough weight: 1,889 g. Active time: about 45 minutes.
Total time: about 3 hours (mostly proofing).

INGREDIENTS -- THE DOUGH
-------------------------
Every amount is weighed, not scooped. A kitchen scale is the whole secret.

  1,000 g  high-protein flour (bread flour, about 13% protein)   100.0%
    420 ml whole milk, warmed to 38 C (100 F)                    42.0%
    120 g  caster sugar                                          12.0%
    150 g  eggs -- 3 large eggs, weighed out of the shell        15.0%
     36 g  egg yolks -- 2 large yolks                            3.6%
     30 g  full-cream milk powder                                3.0%
     11 g  instant yeast (about 3 1/2 teaspoons)                  1.1%
     12 g  fine sea salt                                         1.2%
    100 g  unsalted butter, softened, cut into cubes             10.0%
     10 ml vanilla extract (2 teaspoons)                        --

Total dough: 1,889 g. Liquid (milk + eggs + yolks) = 606 g, a 60.6%
hydration: wet enough to stay soft for two days, firm enough to cut clean
rings. The milk powder is not optional garnish -- it is what keeps the crumb
tender and gives the crust its deep golden colour.

EQUIPMENT
---------
Stand mixer with dough hook (or strong arms and 20 minutes), kitchen scale,
thermometer (oil AND dough -- one probe thermometer does both), 8 cm round
cutter + 2.5 cm cutter for the hole, heavy pot or deep fryer, wire rack.

METHOD
------
1. WAKE THE YEAST -- 10 minutes.
   Warm the milk to 38 C: warm as a baby's bath, never hot (above 45 C kills
   the yeast). Stir in 1 tablespoon of the weighed sugar and all 11 g of
   yeast. Rest 5-10 minutes until foamy on top. No foam after 10 minutes
   means dead yeast -- start again with a fresh sachet.

2. MIX THE DOUGH -- 3 minutes.
   In the mixer bowl whisk together the flour, the rest of the sugar, the
   milk powder and the salt. Pour in the foamy milk, the eggs, the yolks and
   the vanilla. Mix on low until no dry flour remains, about 3 minutes. The
   dough will look rough and sticky. That is correct.

3. KNEAD, THEN BUTTER -- 16-20 minutes.
   Knead on medium 8-10 minutes until the dough pulls away from the bowl and
   feels smooth. Add the softened butter in 3 pieces, letting each disappear
   before adding the next, and knead a further 8-10 minutes until the dough
   passes the windowpane test: stretch a walnut-sized piece until it forms a
   thin sheet you can almost see through without tearing. Finished dough
   temperature: 26 C. If the dough is warmer than 28 C, chill it 15 minutes.

4. FIRST PROOF (BULK) -- 60-75 minutes.
   Shape into a smooth ball, place seam-down in a lightly oiled bowl, cover
   tightly. Proof at 26-28 C until doubled in size, 60-75 minutes. In a cold
   kitchen, use the oven with only its light on (about 27 C).

5. CUT -- 10 minutes.
   Punch the dough down gently. Roll on a lightly floured surface to exactly
   1.5 cm thick. Cut 8 cm rounds, then punch a 2.5 cm hole in the centre of
   each. You will get 40 rings; re-roll the scraps once only, for the holes
   and a few extra rings. Over-rolled scraps make tough donuts. Rest the cut
   rings 5 minutes on floured trays.

6. SECOND PROOF -- 30-40 minutes.
   Cover loosely and proof until the rings are 1.5 times their size and
   visibly puffy, 30-40 minutes at 26-28 C. Judge with the poke test: press
   a fingertip in gently. If it springs back instantly, wait longer. If it
   springs back slowly, fry now. If the dent stays, it is over-proofed --
   see Tip 2.

7. FRY -- 60-75 seconds per side.
   Heat neutral oil (sunflower or rice bran) to 170-175 C in a heavy pot,
   at least 5 cm deep. Fry 2-3 donuts at a time so the oil temperature does
   not crash. 60-75 seconds per side, until deep golden brown. A donut is
   done when it floats high, smells of toasted butter, and reads 93 C
   inside on a probe thermometer. Lift out with a slotted spoon and drain
   on a wire rack, never on paper towels (see Tip 3). Let the oil come back
   to 170-175 C between batches. Fry the holes 45 seconds total.

8. GLAZE WHILE WARM -- 10 minutes.
   Glaze when the donuts are warm to the touch, about 10 minutes after
   frying: warm enough that the glaze flows and sets glossy, cool enough
   that it does not melt straight off. Dip the top, lift, let the excess
   drip 5 seconds, set on the rack.

TOPPING 1 -- CLASSIC VANILLA BEAN GLAZE
----------------------------------------
  200 g icing sugar, sifted
   45 ml whole milk
   10 ml vanilla extract (or the seeds of 1 vanilla bean)
    1 g  fine sea salt (a pinch)

Whisk until smooth and thick as ribbon: it should fall off the spoon in a
slow, unbroken thread. Too thick? Add milk 5 ml at a time. Too thin? Add
icing sugar 10 g at a time. Dip the donut top, scatter with rainbow
sprinkles if you like, and let it set 15 minutes into a thin crackling
shell. This is the bakery-window classic: sweet, vanilla-warm, shattering
softly under the teeth.

TOPPING 2 -- DARK CHOCOLATE GANACHE WITH TOASTED HAZELNUT
----------------------------------------------------------
  150 g dark chocolate (60-70% cocoa), finely chopped
  100 ml double cream
   15 g unsalted butter
   30 g hazelnuts, toasted, skinned, finely chopped (optional)

Heat the cream to 80 C -- steaming, not boiling. Pour over the chocolate,
rest 2 minutes untouched, then stir from the centre out until glossy. Stir
in the butter until melted. Cool 5 minutes until it coats a spoon thickly.
Dip the donut top, sprinkle with hazelnut, set 20 minutes. The ganache
lands dark and barely sweet against the pillowy dough: the grown-up donut.

THREE FAIL-PROOF TIPS
---------------------
1. THE THERMOMETER IS NOT OPTIONAL.
   Below 165 C the donut sits in the oil and drinks it -- greasy, heavy,
   soggy by the second bite. Above 180 C it browns in 30 seconds while the
   centre stays raw and doughy. Hold 170-175 C the whole batch. No
   thermometer? Drop a 2 cm scrap of dough in: it must sizzle hard, rise
   at once, and turn golden in 60 seconds. If it sinks or browns instantly,
   the oil is wrong -- wait or cool it down.

2. THE POKE TEST SAVES EVERY BATCH.
   Under-proofed donuts burst and split in the oil; over-proofed ones
   collapse flat and soak up grease. Press the dough gently with a floured
   fingertip before frying: instant spring-back means wait 10 more minutes;
   slow spring-back means fry now; a dent that stays means it is
   over-proofed -- fry immediately anyway (it will still taste good, just
   slightly flatter), and next time shorten the second proof by 10 minutes.

3. RACK, NEVER PAPER.
   Paper towels trap steam under a hot donut: the bottom goes damp and the
   crust loses its crisp edge in a minute. A wire rack lets steam escape
   underneath, so the crust stays crisp while the crumb stays soft. The
   same rule applies to storage: keep glazed donuts in a single layer in an
   airtight container at room temperature and eat within 2 days, or freeze
   them unglazed for up to 1 month and glaze after thawing.

STORAGE
-------
Best eaten the day they are made, still faintly warm. Keep 2 days airtight
at room temperature; re-warm 8 seconds in the microwave to bring back the
fresh-fried softness. Freeze unglazed donuts up to 1 month; thaw 1 hour,
glaze, serve.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
