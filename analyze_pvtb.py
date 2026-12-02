import numpy as np
import pandas as pd

file_path = "pvtb.data.2026-115034401.txt"   # 改成你的學號檔名

df = pd.read_csv(file_path, sep=r"\s+")
df.columns = df.columns.str.strip()

outcome = pd.to_numeric(df["outcome"], errors="coerce")
rt = pd.to_numeric(df["rt"], errors="coerce")

# --- Basic trial statistics ---
is_false_start = (outcome == 2) | (rt < 100)                       # 提前按 / RT < 100 ms
is_lapse = ~is_false_start & ((rt >= 500) | (outcome == 3))        # RT >= 500 ms
is_valid = ~is_false_start & ~is_lapse                             # 100 <= RT < 500 ms

total_trials = len(df)
n_false = int(is_false_start.sum())
n_lapse = int(is_lapse.sum())
n_valid = int(is_valid.sum())
n_error = n_false + n_lapse

# --- 7 standard PVT metrics：使用所有 RT >= 100 ms 的反應（含 lapse） ---
rts = rt[rt >= 100].dropna().values.astype(float)
srt = np.sort(rts)
k = max(1, int(np.ceil(len(srt) * 0.1)))

summary = {
    "Total Trials": total_trials,
    "Valid Trials (100-499 ms)": n_valid,
    "Error Trials": n_error,
    "  - False Starts (RT < 100 ms)": n_false,
    "  - Lapses (RT >= 500 ms)": n_lapse,
    "1. Mean RT (ms)": round(rts.mean(), 2),
    "2. Median RT (ms)": round(np.median(rts), 2),
    "3. Mean 1/RT (s^-1)": round((1000.0 / rts).mean(), 3),
    "4. Fastest 10% RT (ms)": round(srt[:k].mean(), 2),
    "5. Slowest 10% RT (ms)": round(srt[-k:].mean(), 2),
    "6. Lapses": n_lapse,
    "7. False Starts": n_false,
}

print("=== PVT-B Performance Summary ===")
for key, v in summary.items():
    print(f"{key:<34}: {v}")

# 對照用：與 PsyToolkit 結算畫面相同（只含 outcome 1）
print("\n[Check] Mean RT of valid trials only:", round(rt[is_valid].mean(), 2), "ms")
