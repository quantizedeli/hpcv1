"""
Agent C - Excel envanteri script (one-shot).
Outputs an inventory JSON to stdout for parsing.
"""
import json
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    print("ERROR: openpyxl not installed", file=sys.stderr)
    sys.exit(1)

ROOT = Path(r"c:/Users/Hakan Yakut/Desktop/ahmet/nucdatav2-truba")

# Files to scan: (group_label, path_relative_to_ROOT)
FILES = [
    # Snapshot
    ("snapshot", "thesis/_data_snapshot/2026-05-21/AAA2_Complete_MM.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/AAA2_Complete_QM.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/AAA2_Original_vs_Predictions.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/MASTER_CROSS_MODEL_REPORT.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/THESIS_COMPLETE_RESULTS.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/Unknown_Nuclei_Results.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/automl_improvement_report.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/bootstrap_ci_results.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/paired_test_results.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/pfaz12_statistical_tests.xlsx"),
    ("snapshot", "thesis/_data_snapshot/2026-05-21/robustness_summary.xlsx"),
    # PFAZ6
    ("pfaz06_reports", "hpcv1_outputs/reports/THESIS_COMPLETE_RESULTS.xlsx"),
    ("pfaz06_reports", "hpcv1_outputs/reports/ANFIS_Comprehensive_Report_20260521_025741.xlsx"),
    ("pfaz06_reports", "hpcv1_outputs/reports/ai_models_chart.xlsx"),
    ("pfaz06_reports", "hpcv1_outputs/reports/anfis_models_chart.xlsx"),
    # PFAZ5
    ("pfaz05_cross_model", "hpcv1_outputs/cross_model_analysis/MASTER_CROSS_MODEL_REPORT.xlsx"),
    # PFAZ4
    ("pfaz04_unknown_predictions", "hpcv1_outputs/unknown_predictions/Unknown_Nuclei_Results.xlsx"),
    ("pfaz04_unknown_predictions", "hpcv1_outputs/unknown_predictions/AAA2_Original_vs_Predictions.xlsx"),
    # PFAZ12
    ("pfaz12_advanced_analytics", "hpcv1_outputs/advanced_analytics/ai_vs_anfis/paired_test_results.xlsx"),
    ("pfaz12_advanced_analytics", "hpcv1_outputs/advanced_analytics/bootstrap_ci/bootstrap_ci_results.xlsx"),
    ("pfaz12_advanced_analytics", "hpcv1_outputs/advanced_analytics/nuclear_patterns/nuclear_pattern_analysis_20260521_044544.xlsx"),
    ("pfaz12_advanced_analytics", "hpcv1_outputs/advanced_analytics/statistical_tests/pfaz12_statistical_tests.xlsx"),
    # PFAZ13
    ("pfaz13_automl", "hpcv1_outputs/automl_results/automl_improvement_report.xlsx"),
    ("pfaz13_automl", "hpcv1_outputs/automl_results/automl_trials_details.xlsx"),
    # PFAZ7
    ("pfaz07_ensemble", "hpcv1_outputs/ensemble_results/ensemble_report_20260521_043151.xlsx"),
    # PFAZ9
    ("pfaz09_aaa2", "hpcv1_outputs/aaa2_results/AAA2_Complete_MM.xlsx"),
    ("pfaz09_aaa2", "hpcv1_outputs/aaa2_results/AAA2_Complete_QM.xlsx"),
]


def inspect(path: Path):
    """Inspect one xlsx; return dict with sheet info."""
    try:
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    except Exception as e:
        return {"error": f"open_fail: {type(e).__name__}: {e}"}

    sheets = []
    for sn in wb.sheetnames:
        try:
            ws = wb[sn]
            # Get column headers from first row
            cols = []
            first_row_iter = ws.iter_rows(min_row=1, max_row=1, values_only=True)
            try:
                first_row = next(first_row_iter)
                cols = [str(c) if c is not None else "" for c in first_row]
            except StopIteration:
                cols = []

            # max_row may be unreliable in read_only; trust it but cap
            try:
                mr = ws.max_row
            except Exception:
                mr = None

            sheets.append({
                "name": sn,
                "columns": cols[:40],  # cap column list at 40
                "col_count": len(cols),
                "row_count_incl_header": mr,
            })
        except Exception as e:
            sheets.append({"name": sn, "error": f"{type(e).__name__}: {e}"})
    wb.close()
    return {"sheets": sheets, "sheet_count": len(sheets)}


def main():
    out = []
    for group, rel in FILES:
        p = ROOT / rel
        entry = {"group": group, "path": str(p), "exists": p.exists()}
        if p.exists():
            try:
                entry["size_bytes"] = p.stat().st_size
            except Exception:
                pass
            entry.update(inspect(p))
        out.append(entry)
    print(json.dumps(out, indent=2, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
