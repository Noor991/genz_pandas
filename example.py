"""
Example usage of genz_pandas
"""

import pandas as pd
from genz_pandas import (
    yeet,
    vibe_check,
    glow_up,
    no_cap,
    slay,
    squad_up,
    disband,
    lowkey,
    periodt,
    main_character,
    send_it,
    its_giving,
)

# Create sample data (mtcars-like)
data = {
    "mpg": [21.0, 21.0, 22.8, 21.4, 18.7, 18.1, 14.3, 24.4, 22.8, 19.2],
    "cyl": [6, 6, 4, 6, 8, 6, 8, 4, 4, 6],
    "hp": [110, 110, 93, 110, 175, 105, 245, 62, 95, 123],
    "wt": [2.620, 2.875, 2.320, 3.215, 3.440, 3.460, 3.570, 3.190, 3.150, 3.440],
    "gear": [3, 3, 4, 3, 3, 3, 3, 4, 4, 4],
}
df = pd.DataFrame(data)

print("Original data:")
print(df)
print("\n" + "=" * 50 + "\n")

# Example 1: Basic filtering and selection
print("Example 1: Yeet and vibe check")
result1 = df.pipe(yeet, df["mpg"] > 20).pipe(vibe_check, "mpg", "cyl", "hp")
print(result1)
print("\n" + "=" * 50 + "\n")

# Example 2: Glow up (mutate)
print("Example 2: Glow up the data")
result2 = df.pipe(glow_up, kpg=lambda x: x["mpg"] * 1.6).pipe(
    glow_up, hp_per_ton=lambda x: x["hp"] / x["wt"]
)
print(result2[["mpg", "kpg", "hp", "hp_per_ton"]])
print("\n" + "=" * 50 + "\n")

# Example 3: Squad up and no cap (group by and summarize)
print("Example 3: Squad up and get real stats")
grouped = squad_up(df, "cyl")
result3 = (
    grouped.pipe(no_cap, avg_mpg=("mpg", "mean"), max_hp=("hp", "max"))
    .pipe(disband)
    .pipe(slay, "avg_mpg", ascending=False)
)
print(result3)
print("\n" + "=" * 50 + "\n")

# Example 4: Lowkey rename
print("Example 4: Lowkey rename columns")
result4 = lowkey(df, miles_per_gallon="mpg", horse_power="hp")
print(result4.columns.tolist())
print("\n" + "=" * 50 + "\n")

# Example 5: Periodt (remove duplicates)
print("Example 5: Periodt - remove duplicates")
result5 = periodt(df, subset="cyl")
print(result5[["cyl", "mpg"]])
print("\n" + "=" * 50 + "\n")

# Example 6: Main character (extract column)
print("Example 6: Main character energy")
mpg_values = main_character(df, "mpg")
print(f"MPG values: {mpg_values.tolist()}")
print(f"Mean MPG: {mpg_values.mean():.2f}")
print("\n" + "=" * 50 + "\n")

# Example 7: Send it (head)
print("Example 7: Send it!")
result7 = send_it(df, 3)
print(result7)
print("\n" + "=" * 50 + "\n")

# Example 8: It's giving (count)
print("Example 8: It's giving statistics")
result8 = its_giving(df, "cyl")
print(result8)
print("\n" + "=" * 50 + "\n")

# Example 9: Full workflow
print("Example 9: The full send - complete analysis")
result9 = (
    yeet(df, df["hp"] > 100)  # Yeet the weak cars
    .pipe(vibe_check, "mpg", "cyl", "hp", "wt")  # Vibe check our columns
    .pipe(
        glow_up,  # Glow up the data
        hp_per_ton=lambda x: x["hp"] / (x["wt"] / 2),
        efficiency=lambda x: x["mpg"] / (x["hp"] / 100),
    )
    .pipe(squad_up, "cyl")  # Squad up by cylinders
    .pipe(
        no_cap,  # Get the real stats
        avg_hp=("hp", "mean"),
        avg_mpg=("mpg", "mean"),
        avg_efficiency=("efficiency", "mean"),
    )
    .pipe(disband)  # Disband the squads
    .pipe(slay, "avg_efficiency", ascending=False)  # Sort by slay factor
    .pipe(send_it, 5)  # Send it!
)
print(result9)
