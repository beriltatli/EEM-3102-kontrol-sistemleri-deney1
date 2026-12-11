# Soru 3 ve Soru 4 grafiklerinin Python/SciPy ile yeniden üretimi (README görselleri için).
# MATLAB betikleriyle aynı transfer fonksiyonları ve aynı süreler kullanılır.
# Çalıştırma: python3 figures/plot_yanitlar.py
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import signal
G = {
 "G1(s) = −7 / (s + 25)": ([-7],[1,25]),
 "G2(s) = 3s / s²": ([3,0],[1,0,0]),
 "G3(s) = (s² − 1) / (s³ + 8s²)": ([1,0,-1],[1,8,0,0]),
 "G4(s) = (2s³ + s² + 6) / (s⁵ + 14s² + 5s + 2)": ([2,1,0,6],[1,0,0,14,5,2]),
 "G5(s) = (8s + 20) / (s⁴ + 6s³ + 13s² + 12s + 4)": ([8,20],[1,6,13,12,4]),
}
t = np.linspace(0,15,3001)
plt.rcParams.update({"font.size":9})
fig, ax = plt.subplots(5,2,figsize=(10,13),constrained_layout=True)
for i,(name,(n,d)) in enumerate(G.items()):
    sys = signal.lti(n,d)
    _, yi = signal.impulse(sys, T=t)
    _, ys = signal.step(sys, T=t)
    ax[i,0].plot(t,yi,color="#1f6feb",lw=1.6); ax[i,1].plot(t,ys,color="#d6336c",lw=1.6)
    k=name.split("(")[0]; ax[i,0].set_title(f"{k}(s) — dürtü yanıtı"); ax[i,1].set_title(f"{k}(s) — basamak yanıtı")
    for a in ax[i]: a.grid(alpha=.35); a.set_xlabel("t (s)"); a.set_ylabel("y(t)")
fig.savefig("figures/durtu_basamak.png", dpi=110)
# Soru 4
t4 = np.arange(0,12.0001,0.01); u = 2*np.sin(2*np.pi*1*t4)
_, y, _ = signal.lsim(signal.lti(*G["G5(s) = (8s + 20) / (s⁴ + 6s³ + 13s² + 12s + 4)"]), u, t4)
fig, a = plt.subplots(figsize=(10,3.6),constrained_layout=True)
a.plot(t4,u,color="#adb5bd",lw=1.2,label="Giriş u(t) = 2·sin(2π·1·t)")
a.plot(t4,y,color="#1f6feb",lw=1.8,label="Çıkış y(t)")
a.set_title("Soru 4 — G5(s) sinüzoidal giriş yanıtı"); a.set_xlabel("t (s)"); a.grid(alpha=.35); a.legend(loc="upper right")
fig.savefig("figures/sinuzoidal.png", dpi=110)
print("ok", np.round(y[-200:].max(),3))
