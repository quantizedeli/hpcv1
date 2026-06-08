"""Master verification (KURAL 29 — read-only, no training/commit).

Compares STORED metrics (metrics_*.json from PFAZ2) against RE-PREDICTION
of the saved PKL on the exported val/test.xlsx. Surfaces the stored-val
anomaly discovered during nuclear-data GÖREV 0 verification (2026-06-03).
"""
import json, glob, os, warnings
from pathlib import Path
import pandas as pd
import joblib
from sklearn.metrics import r2_score

warnings.filterwarnings("ignore")

ROOT = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet")
FLAT = ROOT / "nucdatav2-truba/docs/thesis-toolkit/nuclear-agent/model-inventory-flat.csv"

flat = pd.read_csv(FLAT)
ai = flat[(flat.success == True)].dropna(subset=["source_file"]).copy()
ai = ai[ai.source_file.astype(str).str.contains("trained_models", na=False)]


def repred(source_file):
    mdir = Path(source_file).parent                      # ...\<DS>\RF\RF_008
    ds_name = mdir.parent.parent.name                    # <DS>
    ds = ROOT / "hpcv1_outputs" / "generated_datasets" / ds_name
    meta = json.load(open(ds / "metadata.json"))
    feats = meta["feature_names"]
    tname = meta["target_names"][0]
    mp = glob.glob(str(mdir / "model_*.pkl"))[0]
    m = joblib.load(mp)
    out = {}
    for sp in ["val", "test"]:
        df = pd.read_excel(ds / f"{sp}.xlsx")
        out[sp] = r2_score(df[tname], m.predict(df[feats]))
    return out


def run(target, limit):
    sub = ai[ai.target == target].head(limit)
    big_val = big_test = tot = 0
    print(f"=== {target} (first {len(sub)} AI models) ===")
    for _, row in sub.iterrows():
        try:
            r = repred(row.source_file)
            dv = abs(row.val_r2 - r["val"])
            dt = abs(row.test_r2 - r["test"])
            tot += 1
            big_val += dv > 0.05
            big_test += dt > 0.05
            cfg = Path(row.source_file).parent.name
            print(f"{cfg:8} val: stored={row.val_r2:.3f} repred={r['val']:.3f} d={dv:.3f}"
                  f" | test: stored={row.test_r2:.3f} repred={r['test']:.3f} d={dt:.3f}")
        except Exception as e:
            print("ERR", str(e)[:70])
    print(f">>> {target}: val mismatch>0.05 in {big_val}/{tot}; test mismatch>0.05 in {big_test}/{tot}\n")


run("QM", 20)
run("MM", 20)
