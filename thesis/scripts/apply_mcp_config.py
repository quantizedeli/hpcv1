"""Claude Desktop MCP config: sadece nucdatav2-truba mount kalsin (kullanici onayi)."""
import json
import shutil
from datetime import datetime
from pathlib import Path

cfg_path = Path(r"C:\Users\Hakan Yakut\AppData\Roaming\Claude\claude_desktop_config.json")

# Backup
backup = cfg_path.with_suffix(f".json.bak-{datetime.now().strftime('%Y%m%d_%H%M%S')}")
shutil.copy(cfg_path, backup)
print(f"Backup: {backup.name}")

with open(cfg_path, "r", encoding="utf-8") as f:
    cfg = json.load(f)

# Tum mevcut MCP mount'lari kaldir
old_mounts = list(cfg.get("mcpServers", {}).keys())
print(f"Mevcut mount'lar (silinecek): {old_mounts}")

cfg["mcpServers"] = {
    "nucdatav2-truba": {
        "command": "cmd",
        "args": [
            "/c", "npx", "-y", "@modelcontextprotocol/server-filesystem",
            r"C:\Users\Hakan Yakut\Desktop\ahmet\nucdatav2-truba",
        ],
    },
}

with open(cfg_path, "w", encoding="utf-8") as f:
    json.dump(cfg, f, ensure_ascii=False, indent=2)

print(f"\nFinal mcpServers:")
for k in cfg["mcpServers"].keys():
    path = cfg["mcpServers"][k]["args"][-1]
    print(f"  - {k:30s} -> {path}")

# Validate
with open(cfg_path, "r", encoding="utf-8") as f:
    test = json.load(f)
print(f"\nJSON validation: OK ({len(test.get('mcpServers', {}))} mount)")
print(f"Config size: {cfg_path.stat().st_size} bytes")

# Diger preferences hala duruyor mu?
prefs = test.get("preferences", {})
print(f"User preferences korundu: {len(prefs)} anahtar")
