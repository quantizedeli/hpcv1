import json
from pathlib import Path
import pandas as pd
import numpy as np

OUTPUT_DIR = Path(r"C:\Users\Hakan Yakut\Desktop\ahmet\hpcv1_outputs")
CURRENT_POOL = OUTPUT_DIR / "trained_models"
OLD_POOL = OUTPUT_DIR / "trained_models_OLD"

def parse_dataset_name(name):
    parts = name.split('_')
    has_anomaly = True
    if len(parts) > 0 and parts[-1] == "NoAnomaly":
        has_anomaly = False
        parts = parts[:-1]
    
    if len(parts) < 6:
        return None
    
    try:
        target = parts[0]
        size = int(parts[1])
        scenario = parts[2]
        featureset = parts[3]
        scaling = parts[4]
        sampling = parts[5]
        
        return {
            'target': target,
            'size': size,
            'scenario': scenario,
            'featureset': featureset,
            'scaling': scaling,
            'sampling': sampling,
            'has_anomaly': has_anomaly,
            'original_name': name
        }
    except (ValueError, IndexError):
        return None

def load_metrics_files(pool_path, pool_name):
    records = []
    if not pool_path.exists():
        return records
    
    metrics_files = list(pool_path.glob("**/metrics_*.json"))
    
    for mfile in metrics_files:
        try:
            with open(mfile, 'r') as f:
                metrics = json.load(f)
            
            parts = mfile.parts
            config = parts[-2] if len(parts) > 2 else "UNKNOWN"
            model = parts[-3] if len(parts) > 3 else "UNKNOWN"
            dataset_name = parts[-4] if len(parts) > 4 else "UNKNOWN"
            
            dataset_info = parse_dataset_name(dataset_name)
            if dataset_info is None:
                continue
            
            record = {
                'pool': pool_name,
                'dataset_name': dataset_name,
                'model': model,
                'config': config,
                'train_r2': metrics.get('train', {}).get('r2'),
                'val_r2': metrics.get('val', {}).get('r2'),
                'test_r2': metrics.get('test', {}).get('r2'),
            }
            record.update(dataset_info)
            records.append(record)
        except Exception:
            pass
    
    return records

print("[INFO] Veri yukleniyor...")
current_records = load_metrics_files(CURRENT_POOL, "GUNCEL")
old_records = load_metrics_files(OLD_POOL, "ESKI")

all_records = current_records + old_records
df = pd.DataFrame(all_records)
df = df.dropna(subset=['test_r2'])

print("[OK] {} kayit yuklendi".format(len(df)))
