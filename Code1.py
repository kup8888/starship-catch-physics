"""Starship Flight 15 kule yakalaması: örnek değerlerle temel mekanik hesaplar.
Sadece standart kütüphane kullanır:  python3 hesap.py
"""
from math import sqrt

# Örnek (yuvarlak) değerler
m, g = 1e5, 9.81            # kütle [kg], yerçekimi ivmesi [m/s^2]
rho, Cd, A = 1.2, 1.0, 450  # hava yoğunluğu [kg/m^3], sürükleme katsayısı, kesit alanı [m^2]

# 1) Belly-flop: sürükleme = ağırlık
vt = sqrt(2 * m * g / (rho * Cd * A))   # terminal hız [m/s]
hava_hacmi = A * vt                     # [m^3/s]
hava_kutlesi = rho * hava_hacmi         # [kg/s]
p = m * vt                              # momentum [kg m/s]
Ek = 0.5 * m * vt**2                    # kinetik enerji [J]

# 2) İniş yakması: a_net = T/m - g = g  =>  T = 2mg
a_net = g
T_burn = m * (a_net + g)                # [N]
h_burn = vt**2 / (2 * a_net)            # [m]
t_burn = vt / a_net                     # [s]
P_ort = Ek / t_burn                     # ortalama frenleme gücü [W]

# 3) Kollara sıfır hızla ulaşma: T = mg
T_hover = m * g

# 4) İki yakalama noktası
F_fit = m * g / 2

print(f"v_t        = {vt:.2f} m/s = {vt*3.6:.1f} km/sa")
print(f"hava akışı = {hava_hacmi:,.0f} m^3/s = {hava_kutlesi:,.0f} kg/s")
print(f"momentum   = {p:.3e} kg m/s   E_k = {Ek/1e6:.1f} MJ")
print(f"T (burn)   = {T_burn/1e6:.3f} MN   h_burn = {h_burn:.1f} m   t_burn = {t_burn:.2f} s")
print(f"P_ort      = {P_ort/1e6:.1f} MW   (kontrol: 0.5*m*a*v_t = {0.5*m*a_net*vt/1e6:.1f} MW)")
print(f"T (hover)  = {T_hover/1e6:.3f} MN")
print(f"F_fit      = {F_fit:,.0f} N = {F_fit/1e6:.2f} MN")
