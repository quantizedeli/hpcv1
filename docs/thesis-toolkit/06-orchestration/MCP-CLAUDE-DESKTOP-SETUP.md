# Claude Desktop MCP Filesystem Server Kurulumu

**Amaç:** Tüm tezsel klasörleri Claude Desktop'a **mount** et — real-time read, zip/upload gereksiz.

**Konum:** `docs/thesis-toolkit/06-orchestration/MCP-CLAUDE-DESKTOP-SETUP.md` (kanon)

## 1. Önkoşul
- Node.js 18+ (`node --version`)
- Yoksa: https://nodejs.org/ LTS

## 2. Claude Desktop Config Dosyası

**Konum (Windows):**
```
%APPDATA%\Claude\claude_desktop_config.json
```
Tam yol:
```
C:\Users\Hakan Yakut\AppData\Roaming\Claude\claude_desktop_config.json
```
Yoksa **oluştur**.

## 3. ÖNERİLEN Config (3-Mount, Tam Erişim)

```json
{
  "mcpServers": {
    "nucdatav2-truba": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Users\\Hakan Yakut\\Desktop\\ahmet\\nucdatav2-truba"
      ]
    },
    "nucdatav2-claude-desktop": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Users\\Hakan Yakut\\Desktop\\ahmet\\nucdatav2-claude-desktop"
      ]
    },
    "nucdatav2-multiseed": {
      "command": "cmd",
      "args": [
        "/c",
        "npx",
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "C:\\Users\\Hakan Yakut\\Desktop\\ahmet\\hpcv1_outputs_multiseed"
      ]
    }
  }
}
```

**Three Mount Açıklamaları:**
- **`nucdatav2-truba`** — ANA AKTİF proje (kod + tez + docs + hpcv1_outputs/), TRUBA pipeline çıktıları (12 GB)
- **`nucdatav2-claude-desktop`** — Filtrelenmiş snapshot (881 MB, eski OLD/archive hariç), eğer Claude Desktop'a hızlı erişim isterse
- **`nucdatav2-multiseed`** — Parent dir multiseed çıktıları (multiseed çalıştırmaları)

> **Not:** `nucdatav2-desktop/` (eski) **mount edilmez** — kullanıcı arşiv için tutuyor.

## 4. Windows Tuzakları (KRİTİK)

### 4.1 `command: "npx"` çalışmaz
**Belirti:** "Server disconnected" / "failed"
**Çözüm:** `command: "cmd"` + `args` başına `/c npx` ekle (yukarıdaki config'de zaten doğru).

### 4.2 JSON Geçerliliği
- Her açılan `{` tam olarak bir `}` ile kapanır
- `mcpServers` bloğundan sonra TEK kapanış
- Online JSON validator (jsonlint.com) veya:
  ```powershell
  Get-Content "$env:APPDATA\Claude\claude_desktop_config.json" | ConvertFrom-Json
  ```

## 5. Yeniden Başlat
- Sistem tepsisinden tam çıkış (sağ tık → Quit)
- Yeniden aç
- Sohbet penceresinin altında **MCP araç ikonları** (çekiç) görünmeli
- Tıkla → 3 sunucu listelenmeli + her birinin tool'ları (read_file, list_directory, search_files)

## 6. Kullanım Örnekleri

Claude Desktop'a sor:
- *"nucdatav2-truba'da en son tez DOCX dosyası hangisi?"*
- *"nucdatav2-truba/docs/thesis-toolkit/00-canon/claude-hatalarim-ve-dersler.md'de KURAL 91'i göster"*
- *"nucdatav2-multiseed'deki multiseed_report.xlsx Aggregated_Stats sheet'ini oku"*
- *"hpcv1_outputs/reports/THESIS_COMPLETE_RESULTS.xlsx 25 sheet'in adlarını listele"*

## 7. Güvenlik (Opsiyonel — Read-Only)

Yazma yetkisi vermek istemiyorsan her `args` sonuna `--readonly` ekle:
```json
"args": ["/c", "npx", "-y", "@modelcontextprotocol/server-filesystem", "...path...", "--readonly"]
```

## 8. Hata Giderme

| Hata | Çözüm |
|---|---|
| `npx not found` | Node.js + npm kur, PATH yenile, Claude Desktop restart |
| MCP ikonu görünmüyor | Config JSON syntax hatası, jsonlint.com test |
| `EACCES` izin | Hedef klasör izinleri (PowerShell admin) |
| Slow first-call | İlk kullanımda npm package indir (~10 sn) |
| `Server disconnected` | Bölüm 4.1 (`cmd /c npx` formatı) |

---

*Kanon konum: `docs/thesis-toolkit/06-orchestration/MCP-CLAUDE-DESKTOP-SETUP.md` | 2026-06-01 | 3-mount tam erişim (truba + claude-desktop + multiseed)*
