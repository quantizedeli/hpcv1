<!-- converted from bootstrap_ci_results.xlsx -->

## Sheet: Summary
| Analysis | Point_Estimate | CI_Lower | CI_Upper | CI_Width |
| --- | --- | --- | --- | --- |
| model_r2_ci.RF | 0.3945422670699266 | 0.3549687474778144 | 0.4321435028200006 | 0.07717475534218626 |
| model_r2_ci.XGBoost | 0.2891926762431559 | 0.2339052856495284 | 0.3422326825897802 | 0.1083273969402517 |
| model_r2_ci.ANFIS | -0.2028990118930309 | -0.4424637487341466 | 0.0254914688447335 | 0.4679552175788801 |
## Sheet: Model_Performance
| Model_Name | Metric | R2_Mean | R2_CI_Lower | R2_CI_Upper | Bootstrap_Std | Bootstrap_N |
| --- | --- | --- | --- | --- | --- | --- |
| model_r2_ci.RF | model_r2_ci.RF | 0.3945422670699266 | 0.3549687474778144 | 0.4321435028200006 | 0.01965915592387141 | 10000 |
| model_r2_ci.XGBoost | model_r2_ci.XGBoost | 0.2891926762431559 | 0.2339052856495284 | 0.3422326825897802 | 0.02781560635992017 | 10000 |
| model_r2_ci.ANFIS | model_r2_ci.ANFIS | -0.2028990118930309 | -0.4424637487341466 | 0.0254914688447335 | 0.1208027356290182 | 10000 |
## Sheet: Model_Comparison
| Model_A | Model_B | Metric | Metric_A | Metric_B | Difference | CI_Lower | CI_Upper | P_Value | Significant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RF | ANFIS | r2 | -inf | -inf |  |  |  | 0 | True |