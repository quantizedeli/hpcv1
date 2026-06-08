import sys
import pathlib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error

DATASET_DIR = pathlib.Path(
    "C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs/generated_datasets"
    "/QM_150_S80_AZB2EMCS_NoScaling_Stratified"
)
FEATURE_COLS = ["A", "Z", "Beta_2_estimated", "magic_character", "SPIN"]
TARGET_CSV_COL = "QM"
TARGET_XLSX_COL = "QUADRUPOLE MOMENT [Q]"
RF_PARAMS = dict(n_estimators=100, max_depth=None, min_samples_split=2, random_state=42, n_jobs=-1)
EXPECTED_VAL_R2 = 0.7354
TOLERANCE = 0.03

print("=" * 60)
print("G0-D HONEST RESIDUALS -- RF_008 train-only")
print("=" * 60)

def read_split_csv(csv_path, xlsx_path):
    xlsx = pd.read_excel(xlsx_path)
    col_names = FEATURE_COLS + [TARGET_CSV_COL]
    df_csv = pd.read_csv(csv_path, header=None, names=col_names)
    qm_csv = df_csv[TARGET_CSV_COL].values
    qm_xlsx = xlsx[TARGET_XLSX_COL].values
    if not np.allclose(qm_csv, qm_xlsx, atol=1e-4):
        col_names2 = [TARGET_CSV_COL] + FEATURE_COLS
        df_csv = pd.read_csv(csv_path, header=None, names=col_names2)
        qm_csv = df_csv[TARGET_CSV_COL].values
        if not np.allclose(qm_csv, qm_xlsx, atol=1e-4):
            print("  [ERROR] QM values do not align. STOPPING.")
            sys.exit(1)
    df = df_csv.copy()
    df["NUCLEUS"] = xlsx["NUCLEUS"].values
    df["A_id"] = xlsx["A"].values
    df["Z_id"] = xlsx["Z"].values
    df["N_id"] = xlsx["N"].values
    print("  Loaded " + str(len(df)) + " rows from " + str(csv_path.name) + " -- QM alignment OK")
    return df

print("")
print("[1] Loading data...")
train_df = read_split_csv(DATASET_DIR / "train.csv", DATASET_DIR / "train.xlsx")
val_df   = read_split_csv(DATASET_DIR / "val.csv",   DATASET_DIR / "val.xlsx")
test_df  = read_split_csv(DATASET_DIR / "test.csv",  DATASET_DIR / "test.xlsx")

X_train = train_df[FEATURE_COLS].values
y_train = train_df[TARGET_CSV_COL].values
X_val   = val_df[FEATURE_COLS].values
y_val   = val_df[TARGET_CSV_COL].values
X_test  = test_df[FEATURE_COLS].values
y_test  = test_df[TARGET_CSV_COL].values
print("  Train: " + str(len(X_train)) + ", Val: " + str(len(X_val)) + ", Test: " + str(len(X_test)))

print("")
print("[2] Fitting RF_008 on train ONLY (val never seen)...")
model = RandomForestRegressor(**RF_PARAMS)
model.fit(X_train, y_train)
print("  RF_008: n_estimators=" + str(RF_PARAMS["n_estimators"]) + ", max_depth=" + str(RF_PARAMS["max_depth"]) + ", min_samples_split=" + str(RF_PARAMS["min_samples_split"]))

pred_val = model.predict(X_val)
honest_val_r2 = r2_score(y_val, pred_val)
print("")
print("[3] SANITY CHECK -- honest val R2 = " + str(round(honest_val_r2, 4)))
print("  Expected ~ " + str(EXPECTED_VAL_R2) + " +/- " + str(TOLERANCE))
if abs(honest_val_r2 - EXPECTED_VAL_R2) <= TOLERANCE:
    print("  [PASS] Within tolerance.")
else:
    print("  [WARN] Deviation = " + str(round(abs(honest_val_r2 - EXPECTED_VAL_R2), 4)))
    print("  Proceeding but flag for master review.")

pred_test = model.predict(X_test)
train_pred = model.predict(X_train)

train_r2  = r2_score(y_train, train_pred)
val_r2    = r2_score(y_val, pred_val)
test_r2   = r2_score(y_test, pred_test)
val_mae   = mean_absolute_error(y_val, pred_val)
test_mae  = mean_absolute_error(y_test, pred_test)
val_maxres  = float(np.max(np.abs(y_val - pred_val)))
test_maxres = float(np.max(np.abs(y_test - pred_test)))
gap_max = max(val_r2, test_r2, train_r2) - min(val_r2, test_r2, train_r2)

print("")
print("[4] HONEST METRICS")
print("  train_r2  = " + str(round(train_r2, 4)))
print("  val_r2    = " + str(round(val_r2, 4)) + "  MAE=" + str(round(val_mae, 4)) + "  MaxAbsResid=" + str(round(val_maxres, 4)))
print("  test_r2   = " + str(round(test_r2, 4)) + "  MAE=" + str(round(test_mae, 4)) + "  MaxAbsResid=" + str(round(test_maxres, 4)))
print("  gap(train-val)  = " + str(round(abs(train_r2 - val_r2), 4)))
print("  gap(train-test) = " + str(round(abs(train_r2 - test_r2), 4)))
consistent = gap_max < 0.15
print("  gap(max-min)    = " + str(round(gap_max, 4)) + "  " + ("CONSISTENT (<0.15)" if consistent else "INCONSISTENT (>=0.15)"))
print("")
print("  [COMPARE] diagnostician (in-sample PKL): val_r2=0.9378, test_r2=0.8786")
print("  [HONEST]  train-only fit:                 val_r2=" + str(round(val_r2, 4)) + ", test_r2=" + str(round(test_r2, 4)))

def make_residual_table(df, y_true, y_pred):
    res = pd.DataFrame({
        "NUCLEUS": df["NUCLEUS"].values,
        "A": df["A_id"].values,
        "Z": df["Z_id"].values,
        "N": df["N_id"].values,
        "QM_true": y_true,
        "QM_pred": y_pred,
        "residual": y_pred - y_true,
        "abs_resid": np.abs(y_pred - y_true),
    }).sort_values("abs_resid", ascending=False).reset_index(drop=True)
    return res

val_res  = make_residual_table(val_df,  y_val,  pred_val)
test_res = make_residual_table(test_df, y_test, pred_test)

print("")
print("[5] VAL RESIDUALS (n=" + str(len(val_res)) + ", sorted by abs_resid desc):")
print(val_res[["NUCLEUS", "QM_true", "QM_pred", "abs_resid"]].to_string(index=False))
print("")
print("    TEST RESIDUALS (n=" + str(len(test_res)) + ", sorted by abs_resid desc):")
print(test_res[["NUCLEUS", "QM_true", "QM_pred", "abs_resid"]].to_string(index=False))

def r2drop_analysis(y_true, y_pred, nuclei_names, split_name):
    base_r2 = r2_score(y_true, y_pred)
    drops = []
    for i in range(len(y_true)):
        mask = np.ones(len(y_true), dtype=bool)
        mask[i] = False
        r2_loo = r2_score(y_true[mask], y_pred[mask])
        drops.append({
            "NUCLEUS": nuclei_names[i],
            "QM_true": y_true[i],
            "QM_pred": y_pred[i],
            "abs_resid": abs(y_pred[i] - y_true[i]),
            "r2_without": r2_loo,
            "r2_drop": base_r2 - r2_loo,
        })
    df_drop = pd.DataFrame(drops).sort_values("r2_drop", ascending=False)
    print("")
    print("[6] R2-DROP -- " + split_name + " (base_r2=" + str(round(base_r2, 4)) + ")")
    print("  positive r2_drop = removing this point RAISES r2 = leverage outlier")
    print(df_drop[["NUCLEUS", "QM_true", "QM_pred", "abs_resid", "r2_without", "r2_drop"]].head(8).to_string(index=False))
    specific_el  = ["Lu", "Au", "Tm", "Rb"]
    specific_num = ["168", "184", "156", "96"]
    print("  --- Specific nuclei in " + split_name + " ---")
    for el, num in zip(specific_el, specific_num):
        row = df_drop[
            df_drop["NUCLEUS"].str.contains(el, na=False) &
            df_drop["NUCLEUS"].str.contains(num, na=False)
        ]
        if not row.empty:
            r = row.iloc[0]
            print("  " + str(r["NUCLEUS"]) + ": r2_drop=" + str(round(r["r2_drop"], 4)) +
                  ", r2_without=" + str(round(r["r2_without"], 4)) +
                  ", abs_resid=" + str(round(r["abs_resid"], 4)))
        else:
            print("  " + el + num + ": not in " + split_name + " split")
    return df_drop

r2drop_analysis(y_val,  pred_val,  val_df["NUCLEUS"].values,  "VAL")
r2drop_analysis(y_test, pred_test, test_df["NUCLEUS"].values, "TEST")

out_csv = pathlib.Path("C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs/g0d-honest-residuals.csv")
combined = pd.concat([val_res.assign(split="val"), test_res.assign(split="test")], ignore_index=True)
combined.to_csv(out_csv, index=False)
print("")
print("[OUTPUT] Residuals saved: " + str(out_csv))
print("[DONE] G0-D complete.")
