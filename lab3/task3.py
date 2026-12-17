import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import trapezoid
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize_scalar, root_scalar

hours_obs = np.array([0.0, 2.0, 4.0, 7.0, 10.0, 13.0, 16.0, 19.0, 22.0, 24.0])
temp_obs = np.array([15.2, 14.0, 13.5, 17.8, 22.6, 26.8, 27.5, 23.1, 18.4, 16.0])

spline = CubicSpline(hours_obs, temp_obs)

hours_grid = np.arange(0.0, 25.0, 1.0)
temp_hourly = spline(hours_grid)

hours_dense = np.linspace(0.0, 24.0, 1000)
temp_dense = spline(hours_dense)

res_max = minimize_scalar(lambda h: -float(spline(h)), bounds=(0.0, 24.0), method="bounded")
res_min = minimize_scalar(lambda h: float(spline(h)), bounds=(0.0, 24.0), method="bounded")

max_hour = float(res_max.x)
max_temp = float(spline(max_hour))

min_hour = float(res_min.x)
min_temp = float(spline(min_hour))

mean_temp_day = float(trapezoid(temp_dense, hours_dense) / 24.0)

norm_temp = 22.0
crossing_hours = []
for i in range(len(hours_dense) - 1):
    h1, h2 = hours_dense[i], hours_dense[i + 1]
    y1, y2 = float(spline(h1)) - norm_temp, float(spline(h2)) - norm_temp
    if y1 == 0.0:
        crossing_hours.append(float(h1))
    elif y1 * y2 < 0.0:
        sol = root_scalar(lambda h: float(spline(h)) - norm_temp, bracket=(h1, h2), method="brentq")
        if sol.converged:
            crossing_hours.append(float(sol.root))

fig, ax = plt.subplots(figsize=(10, 5.5))
ax.plot(hours_dense, temp_dense, label="Восстановленная температура (CubicSpline)", linewidth=2)
ax.scatter(hours_obs, temp_obs, color="black", zorder=5, label="Исходные замеры с пропусками")
ax.axhline(norm_temp, color="green", linestyle="--", linewidth=1.5, label="Норма (22.0 °C)")
ax.scatter([max_hour], [max_temp], color="red", s=60, zorder=6, label=f"Максимум ({max_temp:.2f} °C в {max_hour:.2f} ч)")
ax.scatter([min_hour], [min_temp], color="blue", s=60, zorder=6, label=f"Минимум ({min_temp:.2f} °C в {min_hour:.2f} ч)")
if crossing_hours:
    ax.scatter(
        crossing_hours,
        [norm_temp] * len(crossing_hours),
        color="orange",
        marker="D",
        s=50,
        zorder=6,
        label="Пересечение 22.0 °C",
    )

ax.set_title("Теплица — датчик температуры воздуха")
ax.set_xlabel("Время, ч")
ax.set_ylabel("Температура, °C")
ax.set_xticks(np.arange(0, 25, 2))
ax.grid(True, alpha=0.3)
ax.legend()
fig.tight_layout()
fig.savefig("lab3/sensor_temperature.png", dpi=150)
plt.close(fig)

crossings_str = ", ".join(f"{h:.2f} ч" for h in crossing_hours) if crossing_hours else "не пересекала"

lines = [
    "=== АНАЛИТИКА ДАТЧИКА В ТЕПЛИЦЕ (SCIPY) ===",
    "Почасовая восстановленная температура:",
]
for h, t in zip(hours_grid, temp_hourly):
    lines.append(f"  {int(h):02d}:00 — {t:.2f} °C")

lines.append(f"\nМаксимум: {max_temp:.2f} °C (время: {max_hour:.2f} ч)")
lines.append(f"Минимум: {min_temp:.2f} °C (время: {min_hour:.2f} ч)")
lines.append(f"Средняя температура за день (интеграл): {mean_temp_day:.2f} °C")
lines.append(f"Пересечения отметки {norm_temp:.1f} °C: {crossings_str}")

report_text = "\n".join(lines)
print(report_text)

with open("lab3/analytics_sensor.txt", "w", encoding="utf-8") as f:
    f.write(report_text)