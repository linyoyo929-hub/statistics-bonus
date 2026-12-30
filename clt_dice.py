"""中央極限定理模擬：公平骰子
每組擲 n 次取平均，n = 1, 5, 30，各 1,000 組。
骰子母體平均 = 3.5，標準差 = 1.708。
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
for n in [1, 5, 30]:
    rolls = rng.integers(1, 7, size=(1000, n))   # 1,000 組，每組 n 顆骰子
    means = rolls.mean(axis=1)
    print(f"n={n:>2}  平均 = {means.mean():.3f}  標準差 = {means.std(ddof=1):.3f}  理論值 = {1.708/np.sqrt(n):.3f}")
    plt.figure(figsize=(7, 4.5))
    plt.hist(means, bins=np.arange(0.75, 6.76, 0.25), edgecolor="white")
    plt.axvline(3.5, color="red", linestyle="--", label="population mean = 3.5")
    plt.xlabel("Sample mean"); plt.ylabel("Count")
    plt.title(f"Dice sample means, n = {n} (1,000 groups)")
    plt.legend(); plt.tight_layout()
    plt.savefig(f"dice_n{n}.png", dpi=200)
    plt.close()
print("圖已存成 dice_n1.png / dice_n5.png / dice_n30.png")
