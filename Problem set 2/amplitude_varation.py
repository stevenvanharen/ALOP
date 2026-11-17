import math
G = 6.67428e-11 # m^3 kg^-1 s^-2

def amplitude_SI(P, M_p, M_star):
    #ignore sin i for now
    part1 = (2*math.pi*G/P)**(1/3)
    part2 = M_p / math.pow(M_star, 2/3)
    return part1 * part2


period_earth = 365.25 * 24 * 60 * 60
M_p_earth = 5.9722e24 # kg
M_sun = 1.9891e30 # kg

print(amplitude_SI(period_earth, M_p_earth, M_sun))

period_jupiter = 11.86 * period_earth
M_p_jupiter = 1.8982e27 # kg

print(amplitude_SI(period_jupiter, M_p_jupiter, M_sun))

def amplitude(P_d, N_J, N_sun, constant):
    #ignore sin i for now
    part1 = (2*math.pi*G/(P_d))**(1/3)
    part2 = (N_J) / math.pow(N_sun, 2/3)
    return constant*part1 * part2

constants = math.pow(86400, -1/3)* M_p_jupiter * math.pow(M_sun, -2/3)
print(constants)

period_earth_days = 365.25
N_j = M_p_earth/M_p_jupiter

period_jupiter_days = 11.86 * period_earth_days

print(amplitude(period_earth_days, N_j, 1, constants))
print(amplitude(period_jupiter_days, 1, 1, constants))