<!-- converted from pfaz12_statistical_tests.xlsx -->

## Sheet: Summary
| Test | P-Value | Significant | Effect_Size |
| --- | --- | --- | --- |
| one_way_anova | 0.001477345708381504 | True | 0.01145147845046769 |
| paired_t_test | 0.08844858159995485 | False | 0.08582304461533025 |
| wilcoxon | 0.05962004854402216 | False | N/A |
## Sheet: one_way_anova
| test | models | n_models | f_statistic | p_value | significant | eta_squared | interpretation | posthoc_test | posthoc_n_comparisons | posthoc_comparisons |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| one_way_anova | ['RF', 'XGBoost'] | 2 | 10.17086957325124 | 0.001477345708381504 | True | 0.01145147845046769 | small | tukey_hsd | 1 | [{'group1': np.str_('RF'), 'group2': np.str_('XGBoost'), 'meandiff': -0.1053, 'p_adj': 0.0015, 'ci_lower': -0.1702, 'ci_upper': -0.0405, 'significant': np.False_}] |
## Sheet: paired_t_test
| test | model_a | model_b | statistic | p_value | significant | mean_diff | effect_size_cohens_d | ci_lower | ci_upper | n_samples | interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| paired_t_test | RF | XGBoost | 1.70785702412989 | 0.08844858159995485 | False | 0.06093139219865801 | 0.08582304461533025 | -0.009209360822617259 | 0.1310721452199333 | 396 | negligible |
## Sheet: wilcoxon
| test | model_a | model_b | statistic | p_value | significant | median_diff | effect_size_cliffs_delta | n_samples | interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| wilcoxon | RF | XGBoost | 35010 | 0.05962004854402216 | False | 0.07257309860719141 | 0.07080910111213141 | 396 | negligible |
## Sheet: comprehensive
| n_models | paired | alpha | parametric_test | parametric_model_a | parametric_model_b | parametric_statistic | parametric_p_value | parametric_significant | parametric_mean_diff | parametric_effect_size_cohens_d | parametric_ci_lower | parametric_ci_upper | parametric_n_samples | parametric_interpretation | non_parametric_test | non_parametric_model_a | non_parametric_model_b | non_parametric_statistic | non_parametric_p_value | non_parametric_significant | non_parametric_median_diff | non_parametric_effect_size_cliffs_delta | non_parametric_n_samples | non_parametric_interpretation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | True | 0.05 | paired_t_test | RF | XGBoost | 1.70785702412989 | 0.08844858159995485 | False | 0.06093139219865801 | 0.08582304461533025 | -0.009209360822617259 | 0.1310721452199333 | 396 | negligible | wilcoxon | RF | XGBoost | 35010 | 0.05962004854402216 | False | 0.07257309860719141 | 0.07080910111213141 | 396 | negligible |