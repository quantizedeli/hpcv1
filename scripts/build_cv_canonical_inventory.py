"""CV-canonical consistency inventory (KURAL 29 — read-only, no training/commit).

Rationale (verified 2026-06-03 master audit):
  * Saved PKLs are deployment models mutated AFTER the held-out val metric was
    recorded (train+val combine / robustness refit, parallel_ai_trainer.py
    ~L1469-2300). Re-predicting val.xlsx with the saved PKL is therefore
    in-sample on val and must NOT be used to audit consistency.
  * The canonical, honest numbers are the STORED training-time metrics:
      - train_r2          (metrics_*.json: train.r2)        fit on train
      - cv_r2_test_mean   (cv_results_*.json: r2_test_mean) 3/5-fold on train+val  <- honest generalization
      - cv_r2_test_std    (cv_results_*.json: r2_test_std)
      - test_r2           (metrics_*.json: test.r2)         held-out test (valid)
  * Consistency is judged on CV (robust to the 15-point single-split noise),
    not on the fragile single val.xlsx score.

Consistency rule (statistically defensible):
  CONSISTENT if:
    cv_r2_test_mean >= 0.50                       (model actually generalizes)
    AND (train_r2 - cv_r2_test_mean) < 0.25       (limited overfit, train vs CV)
    AND |test_r2 - cv_r2_test_mean| <= cv_std + 0.10   (held-out test within CV band)
"""
import json, glob, os
from pathlib import Path
import pandas as pd

ROOT = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet")
TM = ROOT / "hpcv1_outputs" / "trained_models"
OUT = ROOT / "nucdatav2-truba" / "docs" / "thesis-toolkit" / "nuclear-agent"

rows = []
for metrics_fp in glob.glob(str(TM / "**" / "metrics_*.json"), recursive=True):
    mp = Path(metrics_fp)
    cfg = mp.stem.replace("metrics_", "")
    cv_fp = mp.parent / f"cv_results_{cfg}.json"
    ds = mp.parent.parent.parent.name           # <DATASET>
    model = mp.parent.parent.name               # RF / XGB / ...
    target = ds.split("_")[0]
    parts = ds.split("_")
    feature_set = parts[3] if len(parts) > 3 else ""
    scaling = parts[4] if len(parts) > 4 else ""
    sampling = parts[5] if len(parts) > 5 else ""
    try:
        m = json.load(open(metrics_fp))
    except Exception:
        continue
    train_r2 = m.get("train", {}).get("r2")
    val_r2 = m.get("val", {}).get("r2")
    test_r2 = m.get("test", {}).get("r2")
    cv_mean = cv_std = None
    has_pkl = bool(glob.glob(str(mp.parent / "model_*.pkl")))
    if cv_fp.exists():
        try:
            cv = json.load(open(cv_fp)).get("cv_results", {})
            cv_mean = cv.get("r2_test_mean")
            cv_std = cv.get("r2_test_std")
        except Exception:
            pass
    rows.append(dict(target=target, model=model, config=cfg, dataset=ds,
                     feature_set=feature_set, scaling=scaling, sampling=sampling,
                     train_r2=train_r2, val_r2=val_r2, test_r2=test_r2,
                     cv_r2_test_mean=cv_mean, cv_r2_test_std=cv_std,
                     has_pkl=has_pkl, source=metrics_fp))

df = pd.DataFrame(rows)
print(f"total metric records: {len(df)}")
print(f"  with cv_results: {df.cv_r2_test_mean.notna().sum()}")
print(f"  with saved pkl : {df.has_pkl.sum()}")

cvd = df[df.cv_r2_test_mean.notna()].copy()


def consistent(r):
    if r.cv_r2_test_mean is None or r.train_r2 is None or r.test_r2 is None:
        return False
    if r.cv_r2_test_mean < 0.50:
        return False
    if (r.train_r2 - r.cv_r2_test_mean) >= 0.25:
        return False
    band = (r.cv_r2_test_std or 0) + 0.10
    if abs(r.test_r2 - r.cv_r2_test_mean) > band:
        return False
    return True


cvd["consistent"] = cvd.apply(consistent, axis=1)
for tgt in ["MM", "QM"]:
    t = cvd[cvd.target == tgt]
    c = t[t.consistent]
    print(f"\n{tgt}: {len(t)} cv-models | CONSISTENT={len(c)} | "
          f"best cv_mean(consistent)={c.cv_r2_test_mean.max() if len(c) else 'NONE'}")
    if len(c):
        top = c.sort_values("cv_r2_test_mean", ascending=False).head(5)
        print(top[["model", "feature_set", "scaling", "train_r2",
                   "cv_r2_test_mean", "cv_r2_test_std", "test_r2"]].round(3).to_string(index=False))

# write outputs
flat_out = OUT / "model-inventory-cv-canonical.csv"
cvd.to_csv(flat_out, index=False)
xl_out = OUT / "basarili-model-envanteri-CV.xlsx"
with pd.ExcelWriter(xl_out) as w:
    cvd[cvd.consistent].sort_values("cv_r2_test_mean", ascending=False).to_excel(w, "TUTARLI_CV", index=False)
    cvd[~cvd.consistent].to_excel(w, "TUTARSIZ_CV", index=False)
    piv = cvd.pivot_table(index=["target", "feature_set"], values="consistent",
                          aggfunc=["sum", "count"]).reset_index()
    piv.columns = ["target", "feature_set", "tutarli", "toplam"]
    piv.sort_values(["target", "tutarli"], ascending=[True, False]).to_excel(w, "Kirilim", index=False)
print(f"\nwrote: {flat_out.name}, {xl_out.name}")
