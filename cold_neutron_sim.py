import os
import numpy as np
import matplotlib.pyplot as plt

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

# Түрлі толқын ұзындықтары үшін салыстырмалы кесте деректері
wavelengths_nm = [0.20, 0.30, 0.40, 0.50, 0.60, 0.80, 1.00]
print("\n" + "="*62)
print(f"{'λ (нм)':<10} | {'v (м/с)':<12} | {'E_k (Дж)':<15} | {'E_k (мэВ)':<12}")
print("-"*62)
for lam_nm in wavelengths_nm:
    lam_m = lam_nm * 1e-9
    v = h / (m_n * lam_m)
    e_j = 0.5 * m_n * (v ** 2)
    e_mev = (e_j / eV) * 1e3
    marker = " <-- НЫСАНА" if np.isclose(lam_nm, 0.50) else ""
    print(f"{lam_nm:<10.2f} | {v:<12.2f} | {e_j:<15.4e} | {e_mev:<12.3f}{marker}")
print("="*62 + "\n")

os.makedirs("images", exist_ok=True)

# ==========================================
# 2. ДЕ-БРОЙЛЬ ТӘУЕЛДІЛІК ГРАФИКТЕРІ
# ==========================================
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
plt.close(fig)

# ==========================================
# 3. OPENMC МОДЕЛІ ЖӘНЕ TALLY КЕСТЕСІ
# ==========================================
try:
    import openmc

    cold_moderator = openmc.Material(name="Liquid Hydrogen Moderator")
    cold_moderator.add_nuclide("H1", 1.0)
    cold_moderator.set_density("g/cm3", 0.0708)
    cold_moderator.temperature = 20.0
    materials = openmc.Materials([cold_moderator])
    materials.export_to_xml()

    sphere = openmc.Sphere(r=10.0, boundary_type="vacuum")
    cell = openmc.Cell(name="Cold_Neutron_Chamber", fill=cold_moderator, region=-sphere)
    geometry = openmc.Geometry([cell])
    geometry.export_to_xml()

    source = openmc.IndependentSource()
    source.space = openmc.stats.Point((0.0, 0.0, 0.0))
    source.angle = openmc.stats.Isotropic()
    source.energy = openmc.stats.Discrete([E_eV], [1.0])

    settings = openmc.Settings()
    settings.run_mode = "fixed source"
    settings.particles = 10000
    settings.batches = 20
    settings.source = source
    settings.export_to_xml()

    # Энергия интервалдары бойынша Tally
    energy_bins = np.array([1e-4, 1e-3, 3e-3, 5e-3, 1e-2, 1e-1])  # эВ
    tally = openmc.Tally(name="cold_neutron_flux")
    tally.filters = [openmc.EnergyFilter(energy_bins)]
    tally.scores = ["flux", "absorption", "scatter"]
    tallies = openmc.Tallies([tally])
    tallies.export_to_xml()

    if "OPENMC_CROSS_SECTIONS" in os.environ:
        openmc.run(output=False)
        with openmc.StatePoint("statepoint.20.h5") as sp:
            t_res = sp.get_tally(name="cold_neutron_flux")
            df = t_res.get_pandas_dataframe()
            print("\n=== OPENMC TALLY НӘТИЖЕЛЕР КЕСТЕСІ ===")
            print(df.to_string(index=False))
            df.to_csv("openmc_tally_results.csv", index=False)
            print("Кесте openmc_tally_results.csv файлына сақталды.")
    else:
        print("OPENMC_CROSS_SECTIONS орнатылмаған — OpenMC Tally кестесі өткізілді.")

except ImportError:
    print("OpenMC орнатылмаған — тек аналитикалық кесте мен график жасалды.")