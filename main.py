import os
from pathlib import Path

TEXT = """Kitchen Perfumery: Inspired-by La Vie Est Belle (50g)
Original sweet-floral blend, public notes only. Use fragrance oils/accords for each note, on a 0.1g scale.
Top: blackcurrant 0.6g, pear 0.8g.
Heart: iris 1.2g, jasmine 1.0g, orange blossom 0.8g.
Base: praline 1.8g, vanilla 1.6g, patchouli 0.7g, tonka bean 0.5g.
Plus perfumer's alcohol 41.0g (total 50.0g, 18% fragrance).
Mix base, then heart, then top in a clean glass beaker; swirl 1 minute. Add alcohol slowly, swirl again, funnel into a labelled amber spray bottle. Macerate in a dark cupboard 14 days, shaking gently daily for the first week, then rest 2 days; test on a blotter before wearing.
Patch test: spray once on inner elbow, wait 24 hours, and do not use if redness or itching appears; keep away from eyes and flames.
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
