"""Kerala monsoon bivariate normal atlas - Krishnendhu P
X = daily rainfall (mm), Y = river crest (m). Parameters are illustrative, not gauge data."""
import os, numpy as np, matplotlib.pyplot as plt
from scipy.stats import norm, multivariate_normal

mx, my, sx, sy, r = 60, 6.0, 25, 1.2, 0.75
mean = np.array([mx, my]); S = np.array([[sx*sx, r*sx*sy], [r*sx*sy, sy*sy]])
dist = multivariate_normal(mean, S)
x, y = np.linspace(mx-3*sx, mx+3*sx, 60), np.linspace(my-3*sy, my+3*sy, 60)
X, Y = np.meshgrid(x, y); P = np.dstack((X, Y))
os.makedirs("figures", exist_ok=True)

def surface(A, B, Z, title, name, labels=("Rainfall x (mm)", "Crest y (m)")):
    ax = plt.figure(figsize=(7, 5.5)).add_subplot(projection="3d")
    ax.plot_surface(A, B, Z, cmap="viridis")
    ax.set(title=title, xlabel=labels[0], ylabel=labels[1])
    plt.savefig(f"figures/{name}.png", dpi=150); plt.close()

surface(X, Y, dist.pdf(P), "Joint PDF f(x,y)", "pdf")
surface(X, Y, dist.cdf(P), "Joint CDF F(x,y)", "cdf")
T1, T2 = np.meshgrid(np.linspace(-.08, .08, 80), np.linspace(-1.5, 1.5, 80))
lin = mx*T1 + my*T2
quad = sx*sx*T1**2 + 2*r*sx*sy*T1*T2 + sy*sy*T2**2
tl = ("t1", "t2")
surface(T1, T2, lin + quad/2, "Log MGF ln M(t1,t2)", "mgf", tl)
surface(T1, T2, np.exp(-quad/2)*np.cos(lin), "Real part of CF", "cf", tl)

plt.contourf(X, Y, dist.pdf(P), 12); plt.colorbar()
plt.xlabel("Rainfall (mm)"); plt.ylabel("Crest (m)"); plt.title("Contours of f(x,y)")
plt.savefig("figures/contour.png", dpi=150); plt.close()

fig, a = plt.subplots(2, 2, figsize=(11, 7))
a[0,0].plot(x, norm.pdf(x, mx, sx)); a[0,0].set_title("Marginal of X")
a[0,1].plot(y, norm.pdf(y, my, sy)); a[0,1].set_title("Marginal of Y")
for x0 in (30, 60, 120):
    a[1,0].plot(np.linspace(1, 11, 200), norm.pdf(np.linspace(1, 11, 200), my+r*sy/sx*(x0-mx), sy*np.sqrt(1-r*r)), label=f"x={x0}")
for y0 in (4.5, 6, 8):
    a[1,1].plot(np.linspace(0, 140, 200), norm.pdf(np.linspace(0, 140, 200), mx+r*sx/sy*(y0-my), sx*np.sqrt(1-r*r)), label=f"y={y0}")
a[1,0].set_title("Y | X = x"); a[1,1].set_title("X | Y = y"); a[1,0].legend(); a[1,1].legend()
plt.tight_layout(); plt.savefig("figures/marginals_conditionals.png", dpi=150); plt.close()

fig, a = plt.subplots(1, 3, figsize=(13, 4))
for ax, rr in zip(a, (-.75, 0, .75)):
    ax.contour(X, Y, multivariate_normal(mean, [[sx*sx, rr*sx*sy], [rr*sx*sy, sy*sy]]).pdf(P))
    ax.set_title(f"rho = {rr}")
plt.tight_layout(); plt.savefig("figures/rho_effect.png", dpi=150)
