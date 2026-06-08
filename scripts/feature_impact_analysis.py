import warnings; warnings.filterwarnings("ignore")
import pandas as pd, numpy as np
from pathlib import Path
from scipy import stats
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.feature_selection import mutual_info_regression
from sklearn.model_selection import KFold
from sklearn.metrics import r2_score
from sklearn.inspection import permutation_importance
from sklearn.preprocessing import LabelEncoder
from scipy.stats import rankdata

DATA = Path(r"C:/Users/Hakan Yakut/Desktop/ahmet/hpcv1_outputs/aaa2_results/aaa2_enriched_with_theory.csv")
OUTD = Path(r"C:/Users/Hakan Yakut/Desktop/ahmet/nucdatav2-truba/docs/thesis-toolkit/nuclear-agent")
OUTD.mkdir(parents=True, exist_ok=True)
df0 = pd.read_csv(DATA)
MM = [c for c in df0.columns if "MAGNETIC" in c][0]
QM = [c for c in df0.columns if "QUADRUPOLE" in c][0]
print(f"Rows={len(df0)} MM_n={df0[MM].notna().sum()} QM_n={df0[QM].notna().sum()}")
df = df0.copy()
for col in ["deformation_type","nucleus_collective_type"]:
    le=LabelEncoder(); df[col]=le.fit_transform(df[col].astype(str))
EXC={MM,QM,"NUCLEUS","is_doubly_magic","is_double_magic","is_magic","is_singly_magic","Nn","Np"}
BF=[c for c in df.columns if c not in EXC]
Isp=df["SPIN"].astype(float)
den=(Isp+1)*(2*Isp+3)
df["BM_spin_factor"]=np.where(den>0,Isp*(2*Isp-1)/den,0.0)
df["N_shell_transition"]=df["N_magic_dist"]/(df["N_valence"]+1e-6)
df["Z_subshell_proximity"]=df["Z_valence"]/(df["Z_shell_gap"]+1e-6)
df["odd_odd_indicator"]=(df["Z"]%2)*(df["N"]%2)
NF=["BM_spin_factor","N_shell_transition","Z_subshell_proximity","odd_odd_indicator"]
AF=BF+NF
print()
print("=== ODD-ODD INDICATOR VERIFICATION ===")
oov=float(df["odd_odd_indicator"].var())
oo_u=sorted(df["odd_odd_indicator"].unique().tolist())
print(f"  unique={oo_u} var={oov:.6f}")
print("  SABIT (sifir varyans) - DATASET E EKLENMESIN" if oov==0 else "  degisken")

def mX(di,fs):
    X=di[fs].copy().select_dtypes(include=[np.number])
    return X.fillna(X.median())

def ana(tc,di,af,lbl):
    print("="*65)
    print(f"HEDEF: {lbl}")
    print("="*65)
    sub=di[[tc]+[f for f in af if f in di.columns]].dropna(subset=[tc])
    fa=[f for f in af if f in sub.columns and f!=tc]
    Xa=mX(sub,fa); y=sub[tc].values
    print(f"  n={len(y)} feats={len(Xa.columns)}")
    print()
    cr=[]
    for f in Xa.columns:
        x=Xa[f].values
        if x.std()<1e-9: pr,sr=0.0,0.0
        else: pr,_=stats.pearsonr(x,y); sr,_=stats.spearmanr(x,y)
        cr.append({"feature":f,"pearson_r":pr,"spearman_r":sr,"abs_pearson":abs(pr),"abs_spearman":abs(sr)})
    cdf=pd.DataFrame(cr)
    mv=mutual_info_regression(Xa,y,random_state=42)
    mdf=pd.DataFrame({"feature":list(Xa.columns),"MI":mv})
    kf=KFold(n_splits=5,shuffle=True,random_state=42)
    fn=list(Xa.columns); nf2=len(fn)
    ri=np.zeros((5,nf2)); gi=np.zeros((5,nf2)); pai=np.zeros((5,nf2)); fr2=[]
    Xn=Xa.values
    for fi,(tr,te) in enumerate(kf.split(Xn)):
        Xtr,Xte=Xn[tr],Xn[te]; ytr,yte=y[tr],y[te]
        rf=RandomForestRegressor(n_estimators=200,random_state=42,n_jobs=-1)
        rf.fit(Xtr,ytr); ri[fi]=rf.feature_importances_
        gb=GradientBoostingRegressor(n_estimators=200,random_state=42,learning_rate=0.05)
        gb.fit(Xtr,ytr); gi[fi]=gb.feature_importances_
        pm=permutation_importance(rf,Xte,yte,n_repeats=10,random_state=42,n_jobs=-1)
        pai[fi]=pm.importances_mean
        fr2.append(float(r2_score(yte,rf.predict(Xte))))
    print(f"  5fold R2: mean={np.mean(fr2):.4f} std={np.std(fr2):.4f} folds={[round(r,4) for r in fr2]}")
    print()
    idf=pd.DataFrame({"feature":fn,"RF_imp_mean":ri.mean(0),"RF_imp_std":ri.std(0),"GBM_imp_mean":gi.mean(0),"GBM_imp_std":gi.std(0),"perm_imp_mean":pai.mean(0),"perm_imp_std":pai.std(0)})
    idf=idf.merge(mdf,on="feature").merge(cdf,on="feature")
    idf["rk_rf"]=rankdata(-idf["RF_imp_mean"])
    idf["rk_perm"]=rankdata(-idf["perm_imp_mean"])
    idf["rk_mi"]=rankdata(-idf["MI"])
    idf["rk_pear"]=rankdata(-idf["abs_pearson"])
    idf["composite_rank"]=idf[["rk_rf","rk_perm","rk_mi","rk_pear"]].mean(1)
    idf=idf.sort_values("composite_rank").reset_index(drop=True)
    pd.set_option("display.width",200)
    pd.set_option("display.float_format","{:.5f}".format)
    t20=idf.head(20)[["feature","RF_imp_mean","RF_imp_std","perm_imp_mean","MI","pearson_r","spearman_r","composite_rank"]]
    print("  TOP-20 (composite rank = RF/perm/MI/Pearson rank mean):")
    print(t20.to_string(index=False))
    print()
    FULL=["A","Z","SPIN","Beta_2","Q0_intrinsic","deformation_type","P_FACTOR","Z_valence","N_valence","Z_shell_gap","N_shell_gap","shell_closure_effect","BE_asymmetry","BE_pairing","BE_total","WS_potential_depth","WS_fermi_energy","nilsson_epsilon","nilsson_omega"]
    IS=[
        ("Base:A,Z,SPIN",["A","Z","SPIN"]),
        ("+Beta_2",["A","Z","SPIN","Beta_2"]),
        ("+Q0_intrinsic",["A","Z","SPIN","Beta_2","Q0_intrinsic"]),
        ("+deformation_type",["A","Z","SPIN","Beta_2","Q0_intrinsic","deformation_type"]),
        ("+P_FACTOR",["A","Z","SPIN","Beta_2","Q0_intrinsic","deformation_type","P_FACTOR"]),
        ("+shell",["A","Z","SPIN","Beta_2","Q0_intrinsic","deformation_type","P_FACTOR","Z_valence","N_valence","Z_shell_gap","N_shell_gap","shell_closure_effect"]),
        ("+BE",["A","Z","SPIN","Beta_2","Q0_intrinsic","deformation_type","P_FACTOR","Z_valence","N_valence","Z_shell_gap","N_shell_gap","shell_closure_effect","BE_asymmetry","BE_pairing","BE_total"]),
        ("+WS_Nilsson",FULL),
        ("+NEW:BM_spin_factor",FULL+["BM_spin_factor"]),
        ("+NEW:N_shell_transition",FULL+["BM_spin_factor","N_shell_transition"]),
        ("+NEW:Z_subshell_proximity",FULL+["BM_spin_factor","N_shell_transition","Z_subshell_proximity"]),
    ]
    print("  INCREMENTAL CV R2 (RF 5-fold):")
    ir=[]
    for sn,fs in IS:
        av=[f for f in fs if f in Xa.columns]
        Xi=sub[av].fillna(sub[av].median())
        rs=[]
        for t2,e2 in kf.split(Xi.values):
            rx=RandomForestRegressor(n_estimators=200,random_state=42,n_jobs=-1)
            rx.fit(Xi.values[t2],y[t2])
            rs.append(float(r2_score(y[e2],rx.predict(Xi.values[e2]))))
        mr,sr=float(np.mean(rs)),float(np.std(rs))
        print(f"    {sn:<45} R2={mr:+.4f}+/-{sr:.4f}  (n={len(av)})")
        ir.append({"set":sn,"n_feats":len(av),"r2_mean":mr,"r2_std":sr})
    print()
    return idf,pd.DataFrame(ir)

qi,qinc=ana(QM,df,AF,"QM (Quadrupole Moment)")
print()
mi,minc=ana(MM,df,AF,"MM (Magnetic Moment)")

print()
print("=== YENI FEATURE VERDICT ===")
for lbl,idf,iinc in [("QM",qi,qinc),("MM",mi,minc)]:
    print(f"--- {lbl} ---")
    for nf in NF:
        if nf=="odd_odd_indicator": print(f"  {nf}: SABIT-KULLANILAMAZ"); continue
        row=idf[idf["feature"]==nf]
        if len(row)==0: continue
        r=row.iloc[0]
        cr_v=r["composite_rank"]; rf_v=r["RF_imp_mean"]; rfs_v=r["RF_imp_std"]
        pm_v=r["perm_imp_mean"]; mi_v=r["MI"]; pr_v=r["pearson_r"]
        print(f"  {nf}: rank={cr_v:.1f}/{len(idf)}  RF={rf_v:.5f}+-{rfs_v:.5f}  perm={pm_v:.5f}  MI={mi_v:.5f}  pearson={pr_v:.4f}")
    br=iinc[~iinc["set"].str.startswith("+NEW")].iloc[-1]["r2_mean"]
    print(f"  Baz(+WS_Nilsson) R2={br:.4f}")
    pv=br
    for _,rw in iinc[iinc["set"].str.startswith("+NEW")].iterrows():
        d=rw["r2_mean"]-pv
        v="KATKI" if d>0.005 else ("ZAYIF" if d>0 else "ETKI_YOK")
        sn=rw["set"]; r2v=rw["r2_mean"]
        print(f"    {sn}: R2={r2v:.4f}  delta={d:+.4f} -> {v}")
        pv=rw["r2_mean"]

qi.to_csv(OUTD/"qm_feature_importance.csv",index=False)
mi.to_csv(OUTD/"mm_feature_importance.csv",index=False)
qinc.to_csv(OUTD/"qm_incremental_r2.csv",index=False)
minc.to_csv(OUTD/"mm_incremental_r2.csv",index=False)
print(f"CSVler kaydedildi: {OUTD}")
