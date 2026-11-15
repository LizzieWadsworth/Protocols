from itertools import product
from plotly_plate import Plate

# 1. Define a professional, soft pastel color palette using hex codes
COLORS = {
    "blank": "#E0E0E0",  # Light gray
    "edge": "#D1E7DD",   # Muted green for edge controls
    "live": "#CFF4FC",   # Light blue
    "dmso": "#B6D4FE",   # Slightly darker blue for DMSO distinction
    "ampb": "#F8D7DA",   # Soft pink
    "drug1": "#E2D9F3",  # Soft purple
    "drug2": "#FFE5D0",  # Soft peach
}

well_dict = {}

# 2. Set up Plate Borders (Columns 1 & 12 as Blank, Rows A & H inner wells as Edge)
for row in "ABCDEFGH":
    well_dict[f"{row}1"] = {"color": COLORS["blank"], "text": "Blank"}
    well_dict[f"{row}12"] = {"color": COLORS["blank"], "text": "Blank"}

for col in range(1, 13):
    well_dict[f"A{col}"] = {"color": COLORS["edge"], "text": "Edge"}
    well_dict[f"H{col}"] = {"color": COLORS["edge"], "text": "Edge"}

# 3. Controls (Column 2)
for row in "BCD":
    well_dict[f"{row}2"] = {"color": COLORS["live"], "text": "Live"}
for row in "EFG":
    well_dict[f"{row}2"] = {"color": COLORS["dmso"], "text": "DMSO"}

# 4. Treatments (Columns 3 to 11) mapped cleanly using a data-driven approach
treatments = [
    (range(3, 6), COLORS["ampb"], "AmpB"),
    (range(6, 9), COLORS["drug1"], "Drug 1"),
    (range(9, 12), COLORS["drug2"], "Drug 2"),
]

for col_range, color, label in treatments:
    for row, col in product("BCDEFG", col_range):
        well_dict[f"{row}{col}"] = {"color": color, "text": label}

# Generate and display the plot
plate = Plate.from_dict(well_dict, n_rows=8, n_columns=12)
fig = plate.plot()
fig.show()
