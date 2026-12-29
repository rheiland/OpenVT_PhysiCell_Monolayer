import numpy as np
from scipy.interpolate import CubicSpline, interp1d
import matplotlib.pyplot as plt

x_vals = np.array([0.663, 0.963, 0.970, 0.980, 0.990, 0.996, 0.998, 0.9991])
y_vals = np.array([15,    38,    42,    51,    72,    107,   133,   241   ])

# (base) M1P~/git/PhysiCell_monolayer/time_numcells_gamma_beta_absolute$ tail gamma_time_10K.csv
# 0.91,177.1319052942503
# 0.92,202.0789176820744
# 0.93,251.4723787598647
# 0.94,322.9041713213078
x_vals = np.array([0.91, 0.92,   0.93, 0.933, 0.935, 0.94])
y_vals = np.array([177.1, 202.1, 251.5, 266,   298,  322.9])


target_y = 68
target_y = 271

# Build interpolating functions (y as independent variable)
linear = interp1d(y_vals, x_vals, kind='linear')
cs     = CubicSpline(y_vals, x_vals)

y_fine = np.linspace(y_vals.min(), y_vals.max(), 500)

x_linear = float(linear(target_y))
x_cubic  = float(cs(target_y))

fig, ax = plt.subplots(figsize=(8, 6))

# Curves
ax.plot(cs(y_fine),     y_fine, color='steelblue',  lw=2,   label='Cubic spline')
ax.plot(linear(y_fine), y_fine, color='darkorange',  lw=1.8, linestyle='--', label='Linear')

print("------ min y=",min(y_vals))
print("------ max y=",max(y_vals))
ydiff = max(y_vals) - min(y_vals)
ydel = (max(y_vals) - min(y_vals))/10.0
# Data points
ax.scatter(x_vals, y_vals, color='black', zorder=5, s=55, label='Data points')

# Interpolated point markers and annotations
ax.axhline(target_y, color='gray', lw=0.8, linestyle=':')
ax.scatter([x_linear], [target_y], color='darkorange', s=90, zorder=6)
ax.scatter([x_cubic],  [target_y], color='steelblue',  s=90, zorder=6)
# ax.annotate(f'Linear:  x = {x_linear:.5f}', xy=(x_linear, target_y),
#             xytext=(0.72, 75), fontsize=9, color='darkorange',
#             arrowprops=dict(arrowstyle='->', color='darkorange', lw=1))
# ax.annotate(f'Cubic:   x = {x_cubic:.5f}', xy=(x_cubic, target_y),
#             xytext=(0.72, 58), fontsize=9, color='steelblue',
#             arrowprops=dict(arrowstyle='->', color='steelblue', lw=1))
ax.annotate(f'Linear:  x = {x_linear:.5f}', xy=(x_linear, target_y),
            xytext=(x_linear, target_y-ydel), fontsize=9, color='darkorange',
            arrowprops=dict(arrowstyle='->', color='darkorange', lw=1))
ax.annotate(f'Cubic:   x = {x_cubic:.5f}', xy=(x_cubic, target_y),
            xytext=(x_linear, target_y+ydel), fontsize=9, color='steelblue',
            arrowprops=dict(arrowstyle='->', color='steelblue', lw=1))

ax.set_xlabel('x', fontsize=12)
ax.set_ylabel('y', fontsize=12)
# ax.set_title('Interpolation: finding x at y = 68', fontsize=13)
ax.set_title(f'Interpolation: finding x at y = {target_y}', fontsize=13)
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('interpolation_plot.png', dpi=150)
plt.show()
