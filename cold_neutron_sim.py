import csv
import os
import matplotlib.pyplot as plt
import numpy as np

# ==========================================
# 1. АНАЛИТИКАЛЫҚ ЕСЕПТЕУЛЕР
# ==========================================
h = 6.62607015e-34      # Планк тұрақтысы (Дж*с)
m_n = 1.674927498e-27   # Нейтрон массасы (кг)
eV = 1.602176634e-19    # 1 эВ (Дж)
lam_target = 0.50e-9    # Толқын ұзындығы: 0.50 нм (м)

v_target = h / (m_n * lam_target)
E_joule = 0.5 * m_n * (v_target ** 2)
E_eV = E_joule / eV
E_meV = E_eV * 1e3

print(f"λ = {lam_target*1e9:.2f} нм")
print(f"v = {v_target:.2f} м/с")
print(f"E = {E_joule:.4e} Дж")
print(f"E = {E_meV:.3f} мэВ ({E_eV:.6f} эВ)")

os.makedirs("images", exist_ok=True)
os.makedirs("tables", exist_ok=True)

# ==========================================
# 2. КЕСТЕНІ БӨЛЕК ФАЙЛДАРҒА САҚТАУ
# ==========================================
wavelengths_nm = [0.20, 0.30, 0.40, 0.50, 0.60, 0.80, 1.00]
rows = []

for lam_nm in wavelengths_nm:
    lam_m = lam_nm * 1e-9
    v = h / (m_n * lam_m)
    e_j = 0.5 * m_n * (v ** 2)
    e_mev = (e_j / eV) * 1e3
    rows.append({
        "lambda_nm": round(lam_nm, 2),
        "velocity_m_s": round(v, 2),
        "energy_J": f"{e_j:.4e}",
        "energy_meV": round(e_mev, 3),
    })

csv_path = "tables/neutron_table.csv"
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=["lambda_nm", "velocity_m_s", "energy_J", "energy_meV"]
    )
    writer.writeheader()
    writer.writerows(rows)

md_path = "tables/neutron_table.md"
with open(md_path, "w", encoding="utf-8") as f:
    f.write("| λ (нм) | v (м/с) | E_k (Дж) | E_k (мэВ) |\n")
    f.write("| :---: | :---: | :---: | :---: |\n")
    for r in rows:
        f.write(
            f"| {r['lambda_nm']:.2f} | {r['velocity_m_s']:.2f} | {r['energy_J']} | {r['energy_meV']:.3f} |\n"
        )

print(f"Кестелер сақталды: {csv_path} және {md_path}")

# ==========================================
# 3. ДЕ-БРОЙЛЬ ТӘУЕЛДІЛІК ГРАФИКТЕРІ
# ==========================================
lam_range = np.linspace(0.1e-9, 1.5e-9, 500)
v_range = h / (m_n * lam_range)
E_meV_range = (0.5 * m_n * v_range**2) / eV * 1e3

fig, axs = plt.subplots(1, 2, figsize=(13, 5))

axs[0].plot(
    lam_range * 1e9,
    v_range,
    color="#1f77b4",
    lw=2.5,
    label=r"$v(\lambda) = \frac{h}{m_n \lambda}$",
)
axs[0].scatter([lam_target * 1e9], [v_target], color="red", zorder=5, s=70)
axs[0].axvline(lam_target * 1e9, color="red", linestyle="--", alpha=0.6)
axs[0].axhline(v_target, color="red", linestyle="--", alpha=0.6)
axs[0].annotate(
    f"λ = 0.50 нм\nv = {v_target:.1f} м/с",
    xy=(0.50, v_target),
    xytext=(0.65, v_target + 800),
    arrowprops=dict(facecolor="black", shrink=0.05, width=1, headwidth=6),
    fontsize=10,
    fontweight="bold",
)
axs[0].set_title("Нейтрон жылдамдығының толқын ұзындығына тәуелділігі")
axs[0].set_xlabel("Толқын ұзындығы, λ (нм)")
axs[0].set_ylabel("Жылдамдық, v (м/с)")
axs[0].grid(True, linestyle=":", alpha=0.7)
axs[0].legend()

axs[1].plot(
    lam_range * 1e9,
    E_meV_range,
    color="#2ca02c",
    lw=2.5,
    label=r"$E_k(\lambda) = \frac{h^2}{2 m_n \lambda^2}$",
)
axs[1].scatter([lam_target * 1e9], [E_meV], color="red", zorder=5, s=70)
axs[1].axvline(lam_target * 1e9, color="red", linestyle="--", alpha=0.6)
axs[1].axhline(E_meV, color="red", linestyle="--", alpha=0.6)
axs[1].annotate(
    f"λ = 0.50 нм\nE = {E_meV:.2f} мэВ",
    xy=(0.50, E_meV),
    xytext=(0.65, E_meV + 15),
    arrowprops=dict(facecolor="black", shrink=0.05, width=1, headwidth=6),
    fontsize=10,
    fontweight="bold",
)
axs[1].set_title("Кинетикалық энергияның толқын ұзындығына тәуелділігі")
axs[1].set_xlabel("Толқын ұзындығы, λ (нм)")
axs[1].set_ylabel("Кинетикалық энергия, E (мэВ)")
axs[1].set_ylim(0, 50)
axs[1].grid(True, linestyle=":", alpha=0.7)
axs[1].legend()

plt.tight_layout()
plt.savefig("images/neutron_plots.png", dpi=300)
plt.close(fig)
print("График images/neutron_plots.png файлына сақталды.")