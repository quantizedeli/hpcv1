# SUMMARY

Nuclear magnetic moments (μ) and electric quadrupole moments (Q) probe
the spatial and spin structure of the nucleon distribution. In odd-odd
nuclei, the coupling of two valence nucleons prevents direct application
of the classical Schmidt estimate, and no systematic machine-learning
benchmark has been reported. The present thesis offers the first
comprehensive comparison of artificial intelligence and adaptive
neuro-fuzzy inference system (ANFIS) approaches for predicting magnetic
and quadrupole moments across 267 odd-odd nuclei satisfying Z%2=1 and
N%2=1.

A physics-informed feature engineering pipeline based on the
semi-empirical mass formula, the Woods-Saxon potential, the Nilsson model
and the shell model was developed; 75 engineered features yielded 34
combinations and 1472 dataset variants. Random Forest (RF), XGBoost and
eight ANFIS configurations were trained under 5-fold cross-validation.
Ensemble learning (PFAZ7), Optuna-TPE AutoML retraining (PFAZ13) and
repeated-measures one-way ANOVA were integrated into the pipeline.

At the individual level, XGBoost achieved the best magnetic-moment
performance with a validation R² of 0.8379, while RF reached the best
quadrupole-moment performance with a validation R² of 0.9138. The QM
ensemble stacking_GBM_meta attained R²=0.8886 and RMSE=0.415 barn,
consistently improving upon individual baselines. The MM ensemble yielded
R²=-3.18; rather than a failure, the outcome is a methodological
discovery exposing the limit of cross-dataset top-N ensemble selection
in the small-data regime. The RF-XGBoost difference was significant at
ANOVA p=0.0015, and the AutoML loop improved 79% of AI models and 50%
of ANFIS models. The study delivers the first systematic ML+ANFIS
benchmark for odd-odd nuclei and an unknown-nucleus prediction
framework spanning 942 model-dataset combinations, pointing future work
toward odd-odd Schmidt-equivalent feature design.

**Keywords:** adaptive neuro-fuzzy inference system, ensemble learning, machine learning, magnetic moment, nuclear moment prediction, odd-odd nuclei, quadrupole moment
