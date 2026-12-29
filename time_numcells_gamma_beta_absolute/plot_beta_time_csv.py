import csv
import matplotlib.pyplot as plt

csv_file = "beta_time_10K.csv"

bvals = []
tvals = []
critical_times = [15, 27, 68, 136, 271, 543]   # factor: 1.1, 2,5, 10, 20, 40
print(f"  critical_times = {critical_times}")
with open(csv_file, newline='') as f:
    reader = csv.DictReader(f)
    for row in reader:
        # bvals.append(float(row['beta']) * 100)
        bvals.append(float(row['beta']))
        tvals.append(float(row['time']))

        num = len(tvals)
        if num > 1:
            for ct in critical_times:
                t_prev = tvals[num-2]
                t = tvals[num-1]
                if ct > t_prev and ct < t:
                    b_low = bvals[num-2]
                    b_high = bvals[num-1]
                    pct = (ct - t_prev) / (t - t_prev)
                    print("pct= ",pct)
                    bval = b_low + pct * (b_high - b_low)
                    # print(f"len(tvals)= {num}, last t={tvals[-1]}")
                    # print(f"t_pre={tvals[num-2]}, t={tvals[num-1]}")
                    print(f"t: {t_prev} < {ct} < {t} ====> beta: {b_low} < {bval} < {b_high}")

fig, ax0 = plt.subplots()
# ax0.plot(bvals, tvals, marker='.', markersize=3,color='k')
# ax0.plot(bvals, tvals, color='k')
# ax0.plot(bvals, tvals, '.-', color='lightskyblue', marker='o', markersize=4)
# ax0.plot(bvals, tvals, '.-', color='orange', marker='o', markersize=4)
ax0.plot(bvals, tvals, '-', color='lightskyblue', marker='o', markersize=4)

# ax0.set_xlim(left=0, right=100)
ax0.set_xlim(left=-0.05, right=1.05)
ax0.set_title(r"$\beta$ sweep ($\gamma=0$)", fontsize=12)
# ax0.set_xlabel(r'$\beta$ (% of $a$-distribution at $10^3$ cells)')
#ax0.set_xlabel(r'$\beta$ (% of $\mathit{a}$-distribution at $10^3$ cells)')
ax0.set_xlabel(r'$\beta$')
ax0.set_yscale('log')
# ax0.set_ylim(0, 10**3) 

ax0.set_ylabel(r"Time to reach $10^4$ cells - (Cell Cycle Time units)")
plt.tight_layout()
plt.savefig('physicell_beta_time_10K.png')
plt.show()
