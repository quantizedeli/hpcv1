"""GERÇEK ANFIS envanteri — 578 per-model metrics_*.json'dan (KURAL 29: read-only).

DİKKAT (ND-PATTERN-13): `anfis_training_summary.json` BAYAT (1/1225, /arf/scratch TRUBA yol hatası).
Gerçek sonuçlar per-model `metrics_*.json` dosyalarında. Bu script onları tarar.
Konum: hem parent (Desktop/ahmet/hpcv1_outputs) hem in-project senkron — ikisi de çalışır.
"""
import json, glob, os
from pathlib import Path
import pandas as pd

ANFIS = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs\anfis_models")
OUT = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba\docs\thesis-toolkit\nuclear-agent")

rows = []
for f in glob.glob(str(ANFIS / "**" / "metrics_*.json"), recursive=True):
    try:
        d = json.load(open(f))
    except Exception:
        continue
    m = d.get("training_meta", {})
    ds = m.get("dataset_name", "")
    rows.append(dict(
        dataset=ds, target=ds.split("_")[0],
        mf=m.get("mf_type"), method=m.get("method"),
        n_inputs=m.get("n_inputs"), n_rules=m.get("n_rules"),
        feats="|".join(m.get("feature_cols", []) or []),
        train=d.get("train", {}).get("r2"),
        val=d.get("val", {}).get("r2"),
        test=d.get("test", {}).get("r2"),
        source=f,
    ))

df = pd.DataFrame(rows)
for c in ["train", "val", "test"]:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.drop_duplicates(subset=["dataset", "mf", "method", "feats", "n_rules", "train", "val", "test"])
df["gap3"] = df[["train", "val", "test"]].max(axis=1) - df[["train", "val", "test"]].min(axis=1)

cons = df[(df.gap3 < 0.15) & (df.test > 0.5)]
print(f"ANFIS models (dedup): {len(df)}")
print(f"MF dagilimi: {df.mf.value_counts().to_dict()}")
print(f"KATI tutarli (gap3<0.15 & test>0.5): {len(cons)}")
print(cons.groupby(['target', 'mf']).size().to_string())

df.sort_values("test", ascending=False).to_csv(OUT / "anfis-gercek-envanteri.csv", index=False)
with pd.ExcelWriter(OUT / "anfis-gercek-envanteri.xlsx") as w:
    cons.sort_values("test", ascending=False).to_excel(w, "TUTARLI", index=False)
    df.sort_values("test", ascending=False).to_excel(w, "TUM", index=False)
    df.pivot_table(index=["target", "mf"], values="test", aggfunc=["size", "median", "max"]).to_excel(w, "MF_kirilim")
print("yazildi: anfis-gercek-envanteri.{csv,xlsx}")
