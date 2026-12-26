# Hall effect in GaN

The Hall carrier density was **11.4% higher at 300 K** than at 180 K. These two measurements allow a comparison between temperatures but cannot establish a temperature dependence model.

![Hall voltage and density at two temperatures](hall.png)

| Temperature | AC (mV) | BD (mV) | Hall magnitude (mV) | Absolute Hall coefficient (m³/C) | Hall density (cm⁻³) |
|---|---:|---:|---:|---:|---:|
| 180 K | −1.27150 | 1.26750 | 1.269500 | 2.283 × 10⁻⁷ | 2.734 × 10¹⁹ |
| 300 K | −1.13950 | 1.13975 | 1.139625 | 2.050 × 10⁻⁷ | 3.045 × 10¹⁹ |

## From eight voltages to one Hall measurement

The workbook contains two current directions for each field direction and contact configuration. For each pair, compute (V⁺ − V⁻)/2 to remove current-independent offsets. Then take half the difference between opposing fields to remove field-even contributions. The AC and BD orientations produce opposite signs, so the combined magnitude is |BD − AC|/2.

For example, at 300 K this gives (1.13975 + 1.13950)/2 = 1.139625 mV. Extra digits show the arithmetic and do not imply instrument accuracy.

With current I = 5 mA from the workbook and lab settings B = 0.556 T and thickness d = 500 nm, the analysis uses |R_H| = |V_H|d/(IB) in SI units. The single-carrier Hall density is 1/(e|R_H|), converted from m⁻³ to cm⁻³ by dividing by 10⁶.

Contact polarity must be established independently to assign carrier type. The workbook contains no separate sheet resistance measurement, so conductivity and mobility are omitted.

## Reproduce

Run from the repository root with Python 3.

```bash
python -m pip install openpyxl matplotlib
python run_analysis.py
```

The script reads the original workbook and regenerates [results.csv](results.csv) and the figure. The interactive calculator in hall_analysis.py also accepts optional sheet resistance.
