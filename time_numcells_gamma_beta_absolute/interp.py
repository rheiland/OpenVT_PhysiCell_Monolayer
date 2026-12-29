import numpy as np
from scipy.interpolate import CubicSpline, interp1d

# Known data points (x_vals, y_vals)
x_vals = np.array([0.663, 0.963, 0.970, 0.980, 0.990, 0.996, 0.998, 0.9991])
y_vals = np.array([15,    38,    42,    51,    72,    107,   133,   241   ])

target_y = 68

# --- Method 1: Linear interpolation ---
linear = interp1d(y_vals, x_vals, kind='linear')
x_linear = float(linear(target_y))

# --- Method 2: Cubic spline interpolation ---
# Note: CubicSpline requires strictly increasing x; here y is our "x" axis
cs = CubicSpline(y_vals, x_vals)
x_cubic = float(cs(target_y))

# --- Method 3: numpy polynomial fit (degree 3) ---
coeffs = np.polyfit(y_vals, x_vals, deg=3)
poly = np.poly1d(coeffs)
x_poly = float(poly(target_y))

print("=" * 45)
print(f"  Interpolating x at y = {target_y}")
print("=" * 45)
print(f"  Linear interpolation : x = {x_linear:.6f}")
print(f"  Cubic spline         : x = {x_cubic:.6f}")
print(f"  Polynomial fit (d=3) : x = {x_poly:.6f}")
print("=" * 45)

# Show the bracketing points for context
lower = [(xv, yv) for xv, yv in zip(x_vals, y_vals) if yv < target_y]
upper = [(xv, yv) for xv, yv in zip(x_vals, y_vals) if yv > target_y]
if lower and upper:
    print(f"\n  Bracketing points:")
    print(f"    Below: x={lower[-1][0]}, y={lower[-1][1]}")
    print(f"    Above: x={upper[0][0]},  y={upper[0][1]}")
