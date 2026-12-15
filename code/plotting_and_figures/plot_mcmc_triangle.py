"""
Generate publication-grade GetDist 2D corner / triangle plot for Early-RBIC MCMC chain
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import getdist.mcsamples as gds
import getdist.plots as gplot

CHAIN_PREFIX = r"D:\research\RBIC_Perturbations\chains\early_rbic_with_shoes"
OUT_FIG1 = r"D:\research\RBIC_Perturbations\figures\fig4_early_rbic_mcmc_triangle.png"
OUT_FIG2 = r"D:\research\RBIC_Overleaf_Uploads\Paper4_Hubble\fig4_early_rbic_mcmc_triangle.png"

samples = gds.loadMCSamples(CHAIN_PREFIX, settings={'ignore_rows': 0.2})
samples.updateBaseStatistics()

# Rename latex labels for nice rendering
samples.paramNames.parWithName("H0").label = r"H_0"
samples.paramNames.parWithName("rdrag").label = r"r_{\rm drag}"
samples.paramNames.parWithName("fde_zc").label = r"f_{\rm EDE}"
samples.paramNames.parWithName("zc").label = r"z_c"
samples.paramNames.parWithName("S8").label = r"S_8"
samples.paramNames.parWithName("ns").label = r"n_s"

g = gplot.get_subplot_plotter(width_inch=8.5)
g.settings.axes_fontsize = 10
g.settings.lab_fontsize = 11
g.settings.legend_fontsize = 10
g.settings.linewidth = 1.8

params_to_plot = ["H0", "rdrag", "fde_zc", "zc", "S8", "ns"]

g.triangle_plot(
    [samples],
    params_to_plot,
    filled=True,
    contour_colors=["#1f77b4"],
    line_args=[{"color": "#1f77b4", "lw": 1.8}],
    title_limit=1,
)

g.export(OUT_FIG1)
g.export(OUT_FIG2)
print(f"Exported triangle plot to {OUT_FIG1} and {OUT_FIG2}")
