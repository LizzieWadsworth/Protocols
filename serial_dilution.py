from plotly_plate import Plate

COLORS = {
    "ampb": "#F8D7DA",   # Soft pink
    "drug1": "#E2D9F3",  # Soft purple
    "drug2": "#FFE5D0",  # Soft peach
    "edge": "#D1E7DD",   # Muted green
}

well_dict = {}

# Concentration steps for 1:2 serial dilution (Rows B -> G)
ampb_concs = ["10 µM", "5 µM", "2.5 µM", "1.25 µM", "0.63 µM", "0.31 µM"]
drug_concs = ["100 µM", "50 µM", "25 µM", "12.5 µM", "6.25 µM", "3.13 µM"]
rows = ["B", "C", "D", "E", "F", "G"]

# Populate treatment wells with their final diluted concentrations
for r_idx, row in enumerate(rows):
    for col in range(3, 6):
        well_dict[f"{row}{col}"] = {"color": COLORS["ampb"], "text": ampb_concs[r_idx]}
    for col in range(6, 9):
        well_dict[f"{row}{col}"] = {"color": COLORS["drug1"], "text": drug_concs[r_idx]}
    for col in range(9, 12):
        well_dict[f"{row}{col}"] = {"color": COLORS["drug2"], "text": drug_concs[r_idx]}

# Mark Row H below treatments as do-not-touch edge barrier
for col in range(3, 12):
    well_dict[f"H{col}"] = {"color": COLORS["edge"], "text": "Edge"}

plate = Plate.from_dict(well_dict, n_rows=8, n_columns=12)
fig = plate.plot()

# Group centers for the 3-column blocks
group_centers = [
    (4, "#A61C3C"),   # AmpB (Columns 3-5)
    (7, "#4A235A"),   # Drug 1 (Columns 6-8)
    (10, "#9C4A1A"),  # Drug 2 (Columns 9-11)
]

for x_center, arrow_color in group_centers:
    # Draw curved serial dilution arrows from Row B (y=1) down to Row G (y=6)
    for y_start in range(1, 6):
        # We use a quadratic bezier curve 'Q' that bows out slightly to the right (x + 0.4) 
        # as it moves from y_start + 0.5 to (y_start + 1) + 0.5
        x_mid = x_center + 0.45  # control point offset for the curve
        y_top = y_start + 0.2
        y_bot = y_start + 0.8
        
        path_str = f"M {x_center},{y_top} Q {x_mid},{y_start + 0.5} {x_center},{y_bot}"
        
        # 1. Add the curved path line
        fig.add_shape(
            type="path",
            path=path_str,
            line=dict(color=arrow_color, width=2.5),
        )
        
        # 2. Add an arrowhead at the bottom of the curve
        fig.add_annotation(
            x=x_center,
            y=y_bot,
            ax=x_mid,
            ay=y_start + 0.6,
            xref="x",
            yref="y",
            axref="x",
            ayref="y",
            showarrow=True,
            arrowhead=2,
            arrowsize=1.1,
            arrowwidth=2.0,
            arrowcolor=arrow_color,
        )
    
    # "Discard 50 µL" badge below Row G
    fig.add_annotation(
        x=x_center,
        y=6.75,
        text="<b>Discard 50 µL</b>",
        showarrow=True,
        arrowhead=2,
        arrowsize=1.1,
        arrowwidth=2.0,
        arrowcolor=arrow_color,
        ax=x_center,
        ay=6.25,
        font=dict(size=9, color=arrow_color),
        bgcolor="rgba(255,255,255,0.92)",
        bordercolor=arrow_color,
        borderwidth=1,
        borderpad=2,
    )

fig.update_layout(
    width=800,
    height=540,
    margin=dict(l=20, r=20, t=40, b=20)
)

fig.show()