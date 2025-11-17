import numpy as np
import matplotlib.pyplot as plt

# Nama subdomain COBIT
labels = [
    "DSS01 (Operations)",
    "DSS02 (Requests / Incidents)",
    "DSS05 (Security Services)",
    "APO01 (Management Framework)",
    "APO07 (Human Resources)",
    "BAI01 (Programs & Projects)",
    "BAI06 (Changes)",
    "MEA01 (Performance / Conformance)"
]

# Nilai maturity (0-5)
values = [
    2.0,  # DSS01
    1.5,  # DSS02
    2.2,  # DSS05
    1.0,  # APO01
    0.8,  # APO07
    1.5,  # BAI01
    1.2,  # BAI06
    0.5,  # MEA01
]

# Untuk menutup polygon radar, tambahkan elemen pertama di akhir
values += values[:1]

# Hitung sudut untuk setiap axis
num_vars = len(labels)
angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
angles += angles[:1]

# Plot
fig, ax = plt.subplots(figsize=(8, 8), subplot_kw=dict(polar=True))
ax.plot(angles, values, color="b", linewidth=2)
ax.fill(angles, values, color="b", alpha=0.25)

# Set labels
ax.set_xticks(angles[:-1])
ax.set_xticklabels(labels, fontsize=10)

# Set rentang radius (0 sampai 5)
ax.set_ylim(0, 5)

# Grid dan ticks radius
ax.set_yticks([1, 2, 3, 4, 5])
ax.set_yticklabels(["1","2","3","4","5"], color="gray", size=8)
ax.grid(color="gray", linestyle="--", linewidth=0.5)

# Judul
ax.set_title("Radar Chart Maturity Level COBIT 5", size=14, pad=20)

plt.tight_layout()
plt.show()
