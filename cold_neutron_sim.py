import os
import numpy as np
import matplotlib.pyplot as plt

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

lam_range = np.linspace(0.1e-9, 1.5e-9, 500)
v_range = h / (m_n * lam_range)
E_meV_range = (0.5 * m_n * v_range**2) / eV * 1e3

fig, axs = plt.subplots(1, 2, figsize=(13, 5))

axs[0].plot(lam_range * 1e9, v_range, color="#1f77b4", lw=2.5, label=r"$v(\lambda) = \frac{h}{m_n \lambda}$")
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

axs[1].plot(lam_range * 1e9, E_meV_range, color="#2ca02c", lw=2.5, label=r"$E_k(\lambda) = \frac{h^2}{2 m_n \lambda^2}$")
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
print("График images/neutron_plots.png файлына сақталды.")