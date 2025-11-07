# genz_pandas 💅

A Python wrapper for pandas that brings GenZ energy to your data analysis. Transform your boring pandas code into something that actually slays.

## Overview

Tired of writing the same old `df.query()`, `df.groupby()`, and `df.agg()`? `genz_pandas` gives you a fresh way to work with pandas DataFrames using GenZ slang that makes your code more fun to write (and read).

This package provides wrapper functions around common pandas operations, letting you express your data transformations in a way that hits different.

**Note:** This package is inspired by the R package [genzplyr](https://hadley.github.io/genzplyr/) by Hadley Wickham, but implemented independently for Python/pandas.

## Quick Start

```bash
pip install genz-pandas
```

```python
import pandas as pd
from genz_pandas import yeet, vibe_check, glow_up, slay

df = pd.DataFrame({'mpg': [20, 30, 15], 'hp': [100, 150, 80]})

result = (
    df
    .pipe(yeet, df['mpg'] > 20)
    .pipe(vibe_check, 'mpg', 'hp')
    .pipe(glow_up, kpg=lambda x: x['mpg'] * 1.6)
    .pipe(slay, 'mpg', ascending=False)
)
```

## Function Reference

| Function | Pandas Equivalent | What It Does |
|----------|------------------|--------------|
| `yeet()` | `query()` / boolean indexing | Filter rows that don't make the cut |
| `vibe_check()` | `df[columns]` | Select only the columns you need |
| `glow_up()` | `assign()` | Add or transform columns |
| `no_cap()` | `agg()` / `describe()` | Calculate summary statistics |
| `slay()` | `sort_values()` | Sort your data |
| `squad_up()` | `groupby()` | Group data together |
| `disband()` | `reset_index()` | Ungroup or reset index |
| `lowkey()` | `rename()` | Rename columns quietly |
| `periodt()` | `drop_duplicates()` | Remove duplicate rows |
| `main_character()` | `df[column]` | Extract a single column |
| `send_it()` | `head()` | Get the first N rows |
| `its_giving()` | `value_counts()` / `size()` | Count unique values |

## Usage Examples

### Filtering and Selecting

```python
from genz_pandas import yeet, vibe_check

# Filter rows and select columns
filtered = (
    df
    .pipe(yeet, df['mpg'] > 20)
    .pipe(vibe_check, 'mpg', 'cyl', 'hp')
)
```

### Transforming Data

```python
from genz_pandas import glow_up

# Add new calculated columns
enhanced = df.pipe(
    glow_up,
    kpg=lambda x: x['mpg'] * 1.6,
    hp_per_ton=lambda x: x['hp'] / x['wt']
)
```

### Grouped Operations

```python
from genz_pandas import squad_up, no_cap, disband, slay

# Group by cylinder and calculate stats
summary = (
    squad_up(df, 'cyl')
    .pipe(no_cap, avg_mpg=('mpg', 'mean'), max_hp=('hp', 'max'))
    .pipe(disband)
    .pipe(slay, 'avg_mpg', ascending=False)
)
```

### Renaming Columns

```python
from genz_pandas import lowkey

# Rename columns subtly
renamed = lowkey(df, miles_per_gallon='mpg', horse_power='hp')
```

### Removing Duplicates

```python
from genz_pandas import periodt

# Get unique values
unique = periodt(df, subset='cyl')
```

### Counting Values

```python
from genz_pandas import its_giving

# Count occurrences
counts = its_giving(df, 'cyl', 'gear')
```

### Extracting Columns

```python
from genz_pandas import main_character

# Get a single column as a Series
mpg_values = main_character(df, 'mpg')
mean_mpg = mpg_values.mean()
```

### Taking Top Rows

```python
from genz_pandas import send_it

# Get first 5 rows
top_5 = send_it(df, 5)
```

## Complete Workflow Example

Here's a full analysis pipeline:

```python
from genz_pandas import (
    yeet, vibe_check, glow_up, squad_up, 
    no_cap, disband, slay, send_it
)

result = (
    yeet(df, df['hp'] > 100)
    .pipe(vibe_check, 'mpg', 'cyl', 'hp', 'wt')
    .pipe(glow_up,
          hp_per_ton=lambda x: x['hp'] / (x['wt'] / 2),
          efficiency=lambda x: x['mpg'] / (x['hp'] / 100))
    .pipe(squad_up, 'cyl')
    .pipe(no_cap,
          avg_hp=('hp', 'mean'),
          avg_mpg=('mpg', 'mean'),
          avg_efficiency=('efficiency', 'mean'))
    .pipe(disband)
    .pipe(slay, 'avg_efficiency', ascending=False)
    .pipe(send_it, 10)
)
```

## How It Works

All functions in `genz_pandas` are thin wrappers around pandas operations. They accept pandas DataFrames (or grouped objects) and return the same types, so they work seamlessly with pandas' `.pipe()` method for chaining operations.

The functions maintain full compatibility with pandas, so you can mix and match with regular pandas code as needed.

## Requirements

- Python 3.8+
- pandas >= 1.3.0

## Installation

```bash
pip install genz-pandas
```

Or install from source:

```bash
git clone https://github.com/yourusername/genz_pandas.git
cd genz_pandas
pip install -e .
```

## Contributing

Contributions are welcome! If you have ideas for more GenZ function names or improvements, feel free to open an issue or submit a pull request.

## License

Noob License - feel free to use this however you want!

## Acknowledgments

This package was inspired by [genzplyr](https://hadley.github.io/genzplyr/), an R package by Hadley Wickham that does something similar for the dplyr package. This is an independent Python implementation for the pandas ecosystem.

## Disclaimer

This package is created for fun and educational purposes. While the code works correctly, you might want to think twice before using it in production environments or formal reports. Your mileage may vary! 😎
