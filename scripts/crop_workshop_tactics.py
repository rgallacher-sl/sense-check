"""
Crop Workshop Tactics PDF pages to right half only and save as PNGs.
Page dimensions: 504 x 413.858 pts. Right half: x0=252.
"""

import fitz  # PyMuPDF
import os

PDF_PATH = r"C:\Users\Ryan\Downloads\Workshop Tactics PDF.pdf"
OUT_DIR = r"c:\Users\Ryan\Documents\GitHub\sense-check\knowledge\facilitation\workshop-tactics\images"
ZOOM = 2  # 2x resolution

# Page index (0-based) -> filename
PAGE_MAP = {
    3: "session-team-time",
    4: "session-project-kickoff",
    5: "session-idea-storm",
    6: "session-design-dash",
    7: "session-get-unstuck",
    8: "session-retrospective",
    9: "sailboat",
    10: "newspaper-headline",
    11: "sticky-steps",
    12: "grow",
    13: "objectives-and-key-results",
    14: "five-whys",
    15: "hopes-and-fears",
    16: "assumption-collecting",
    17: "journey-map",
    18: "service-map",
    19: "empathy-map",
    20: "prototype-persona",
    21: "stakeholder-map",
    22: "roles-and-responsibilities",
    23: "skills-market",
    24: "how-might-we",
    25: "problem-statement",
    26: "hypothesis-statement",
    27: "value-proposition",
    28: "mind-map",
    29: "crazy-eights",
    30: "round-robin",
    31: "storyboard",
    32: "reverse-brainstorm",
    33: "premortem",
    34: "swot-analysis",
    35: "rose-thorn-bud",
    36: "idea-beetle",
    37: "heart-head-hand",
    38: "priority-map",
    39: "impact-effort-map",
    40: "assumption-map",
    41: "blind-vote",
    42: "100-dollars",
    43: "who-what-when",
    44: "start-stop-continue",
    45: "mad-sad-glad",
    46: "three-little-pigs",
    47: "democratic-discussion",
    48: "fishbowl",
    49: "theme-sort",
    50: "t-bar-format",
    51: "session-principles",
    52: "meeting-wizard",
    53: "ice-breakers",
    54: "parking-lot",
    55: "workshop-checklist",
}

doc = fitz.open(PDF_PATH)
mat = fitz.Matrix(ZOOM, ZOOM)

for page_idx, name in PAGE_MAP.items():
    page = doc[page_idx]
    # Crop to right half: x0=252, y0=0, x1=504, y1=413.858
    clip = fitz.Rect(252, 0, 504, 413.858)
    pix = page.get_pixmap(matrix=mat, clip=clip)
    out_path = os.path.join(OUT_DIR, f"{name}.png")
    pix.save(out_path)
    print(f"Saved: {name}.png")

doc.close()
print("Done.")
