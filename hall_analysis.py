"""GaN Hall analysis at 180 K and 300 K. Run with Python 3."""
from math import isfinite

Q = 1.602176634e-19  # C
THICKNESS = 500e-9  # m
CURRENT = 5e-3  # A
FIELD = 0.556  # T


def analyze(hall_mv, sheet_ohms=None):
    """Use offset-corrected Hall voltage and optional sheet resistance."""
    if not isfinite(hall_mv) or hall_mv == 0:
        raise ValueError('Expected a finite nonzero Hall voltage in mV')
    rh = abs(hall_mv) * 1e-3 * THICKNESS / (CURRENT * FIELD)
    # Single-carrier model. Magnitudes avoid assuming contact polarity.
    result = {'|RH| (m^3/C)': rh, 'Hall density (cm^-3)': 1e-6 / (Q * rh)}
    if sheet_ohms is not None:
        if not isfinite(sheet_ohms) or sheet_ohms <= 0:
            raise ValueError('Sheet resistance must be positive and finite')
        sigma = 1 / (sheet_ohms * THICKNESS)
        result['Conductivity (S/m)'] = sigma
        result['Hall mobility (cm^2/V/s)'] = 1e4 * rh * sigma
    return result


if __name__ == '__main__':
    for temperature in (180, 300):
        print(f'GaN at {temperature} K')
        voltage = float(input('Offset-corrected Hall voltage (mV): '))
        sheet = input('Sheet resistance (ohm/square, blank if unknown): ').strip()
        for label, value in analyze(voltage, float(sheet) if sheet else None).items():
            print(f'{label}: {value:.4g}')
