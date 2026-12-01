from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

workbook = Path(
    r"C:\Users\eabha\OneDrive\Documents\a.dataVisualisation\group project"
    r"\PAQ_L_Visualisation_Ready.xlsx"
)

sheet = "Clean Data - gpt"
x_column = "Vigorous activity duration (minutes/session)"
y_column = "Sitting time (hours/day)"

data = pd.read_excel(
    workbook,
    sheet_name=sheet,
    usecols=[x_column, y_column],
).dropna(subset=[x_column, y_column])

ax = sns.kdeplot(
    data=data,
    x=x_column,
    y=y_column,
    fill=True,
    levels=100,
    thresh=0,
    cbar=True,
    cbar_kws={"label": "Relative participant density (%)"},
    cmap="viridis",
)

mappable = ax.collections[-1]
colorbar = mappable.colorbar
max_density = mappable.get_clim()[1]
mappable.set_clim(0, max_density)
percentages = range(0, 101, 20)
colorbar.set_ticks(
    [max_density * percentage / 100 for percentage in percentages],
    labels=[f"{percentage}%" for percentage in percentages],
)

plt.xlabel(x_column)
plt.ylabel(y_column)
plt.title(f"Vigorous activity duration vs daily sitting time")
plt.tight_layout()
plt.show()
