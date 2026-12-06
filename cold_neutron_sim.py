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

print(f"λ = {lam_target*1e9:.2f} нм")
print(f"v = {v_target:.2f} м/с")
print(f"E = {E_joule:.4e} Дж")
print(f"E = {E_meV:.3f} мэВ ({E_eV:.6f} эВ)")

os.makedirs("images", exist_ok=True)

# ==========================================
# 2. ДЕ-БРОЙЛЬ ТӘУЕЛДІЛІК ГРАФИКТЕРІ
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

# ==========================================
# 3. OPENMC МОДЕЛІ ЖӘНЕ МОДЕЛЬ ГРАФИКТЕРІ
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

    # Геометрия қимасының графигі
    plot = openmc.Plot()
    plot.filename = "images/model_geometry"
    plot.width = (25.0, 25.0)
    plot.pixels = (500, 500)
    plot.color_by = "cell"
    plots = openmc.Plots([plot])
    plots.export_to_xml()
    openmc.plot_geometry(output=False)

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

    energy_bins = np.logspace(-4, -1, 100)  # эВ бірлігімен (0.1 мэВ - 100 мэВ)
    tally = openmc.Tally(name="cold_neutron_flux")
    tally.filters = [openmc.EnergyFilter(energy_bins)]
    tally.scores = ["flux"]
    tallies = openmc.Tallies([tally])
    tallies.export_to_xml()

    if "OPENMC_CROSS_SECTIONS" in os.environ:
        openmc.run(output=False)
        with openmc.StatePoint("statepoint.20.h5") as sp:
            flux = sp.get_tally(name="cold_neutron_flux").mean.flatten()

        centers_meV = 0.5 * (energy_bins[:-1] + energy_bins[1:]) * 1e3
        fig_m, ax_m = plt.subplots(figsize=(7, 4.5))
        ax_m.step(centers_meV, flux, where="mid", color="#d62728", lw=2)
        ax_m.axvline(E_meV, color="navy", linestyle="--", label=f"Бастапқы энергия: {E_meV:.2f} мэВ")
        ax_m.set_xscale("log")
        ax_m.set_xlabel("Энергия, E (мэВ)")
        ax_m.set_ylabel("Нейтрон ағыны (шартты бірлік)")
        ax_m.set_title("OpenMC моделі: суық нейтрондардың энергия спектрі")
        ax_m.grid(True, which="both", linestyle=":", alpha=0.6)
        ax_m.legend()
        plt.tight_layout()
        plt.savefig("images/model_spectrum.png", dpi=300)
        plt.close(fig_m)
        print("Модель спектрі images/model_spectrum.png файлына сақталды.")
    else:
        print("OPENMC_CROSS_SECTIONS орнатылмаған — спектр графигі өткізілді.")

except ImportError:
    print("OpenMC орнатылмаған — модель графиктері өткізілді.")