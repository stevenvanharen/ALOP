from astropy.table import Table
from matplotlib import pyplot as plt
import math
import numpy as np

data = Table.read ( "51Peg_mayorqueloz95_alop2026_2027.csv" , format = "ascii.csv")

fig, ax = plt.subplots()
#plt.title("Spectra")
#plt.xlabel("Wavelength (Å)")
#plt.ylabel(r"Flux (erg $\mathregular{cm^{-2}}$ $\mathregular{s^{-1}}$ $\mathregular{\AA^{-1}}$)") # erg/cm2/s/A?, change compared to: https://brightspace.universiteitleiden.nl/d2l/le/lessons/494809/topics/4063078
#plt.xlim(3000, 9000)
#ax.plot(data['JD'],data['vrad'], '.', linewidth=1.0)
ax.errorbar(data['JD'],data['vrad'], data['vrad_uncertainty'], fmt='-', capsize=5.0, ecolor='k',lw=2)
#plt.show()


period_guess = 17.7341 - 13.6242
K_guess = (63.38 - -50.68)/2
v_0_guess = (63.38-50.68)/2
f_0_guess = 3.8




def v_rad(K, f, f_0, v_0):
    return K*math.sin(2*math.pi*(f + f_0)) + v_0

def day_to_phase(day, period):
    return day/period



# v = list()
# for day in days:
#     v.append(v_rad(K_guess, day_to_phase(day, period_guess), f_0_guess))

# ax.plot(days, v)


#a = map(v_rad, periodRange)

#ax.plot(periodRange, a)
# plt.show()
# plt.savefig('plots\\plots.eps', format='eps')
# plt.savefig('plots\\plots.png', format='png')

def chi_square(data, v_rads_model):
    chi2 = 0
    for v_rad, vrad_uncertainty, v_rad_model in zip(data['vrad'], data['vrad_uncertainty'], v_rads_model):
        chi2+=math.pow((v_rad-v_rad_model)/vrad_uncertainty, 2)
    return chi2

#search
periodRange = np.arange(period_guess-1.0, period_guess+1.01, 0.01)
KRange = np.arange(K_guess-10.0, K_guess+11, 1)
f_0Range = np.arange(0, 1.01, 0.01)
v_0Range = np.arange(v_0_guess-3.0, v_0_guess+4, 1)

chi2min = np.inf
periodFit = 4.229899999999978
KFit = 56.03
f_0_Fit = 0.05
v_0_Fit = 7.350000000000001



# def search(periodRange, KRange, f_0Range, v_0Range):
#     for period in periodRange:
#         print(period)
#         for K in KRange:
#             for f_0 in f_0Range:
#                 for v_0 in v_0Range:                
#                     v_rad_model = list()
#                     for day in data['JD']:
#                         v_rad_model.append(v_rad(K, day_to_phase(day, period), f_0, v_0))
#                     chi2 = chi_square(data, v_rad_model)
#                     if chi2 < chi2min:
#                         chi2min = chi2
#                         periodFit = period
#                         KFit = K
#                         f_0_Fit = f_0
#                         v_0_Fit = v_0

def vectorized_search(data, periodRange, KRange, f_0Range, v_0Range):
    # Extract data columns as fast numpy arrays
    jd = np.array(data['JD'])
    vrad = np.array(data['vrad'])
    err = np.array(data['vrad_uncertainty'])
    
    # 1. Use meshgrid to create a 4D grid of parameters
    # This evaluates all parameter permutations natively in C-speed
    P, K, F0, V0 = np.meshgrid(periodRange, KRange, f_0Range, v_0Range, indexing='ij')
    
    # 2. Add a new trailing axis to broadcast math across the 'jd' array
    # Shape of arrays becomes (len_P, len_K, len_F0, len_V0, 1)
    P = P[..., np.newaxis]
    K = K[..., np.newaxis]
    F0 = F0[..., np.newaxis]
    V0 = V0[..., np.newaxis]
    
    # 3. Vectorized calculation for all parameters and all data points at once
    phase = jd / P
    v_rad_model = K * np.sin(2 * np.pi * (phase + F0)) + V0
    
    # 4. Vectorized Chi-Square calculation across the final axis (axis=-1)
    chi2_grid = np.sum(((vrad - v_rad_model) / err) ** 2, axis=-1)
    
    # 5. Find the index of the absolute minimum chi-square
    min_idx = np.unravel_index(np.argmin(chi2_grid), chi2_grid.shape)
    
    # Extract the winning parameters
    return (
        periodRange[min_idx[0]],
        KRange[min_idx[1]],
        f_0Range[min_idx[2]],
        v_0Range[min_idx[3]],
        chi2_grid[min_idx]
    )

# Run the optimized function
periodFit, KFit, f_0_Fit, v_0_Fit, chi2min = vectorized_search(
    data, periodRange, KRange, f_0Range, v_0Range
)

print(periodFit)
print(KFit)
print(f_0_Fit)
print(v_0_Fit)

v = list()
days =  np.arange(0, 40, .01)
for day in days:
    v.append(v_rad(KFit, day_to_phase(day, periodFit), f_0_Fit, v_0_Fit))

ax.plot(days, v, color="black")
plt.show()
