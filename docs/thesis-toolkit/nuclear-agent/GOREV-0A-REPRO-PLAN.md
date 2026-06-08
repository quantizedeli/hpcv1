# GÖREV 0-A-REPRO — Başarılı Modellerin Honest Yeniden-Üretimi + Veri-Analisti Dataset Müdahalesi

> **DURUM:** Kemal ONAYLADI (2026-06-04): A0→A1→A2 başlat. **Optuna (0-B) ÖNCESİ yapılır.**
> Amaç: (1) pipeline/ajan doğruluk doğrulaması, (2) honest baseline, (3) veri-analisti dataset iyileştirme.
> KURAL 29: eğitim onaylı. PKL-deployment YOK; honest train-only (.venv-sklearn152). Çıktı `scripts/g0a_outputs/`.

## ⚠️ ÜÇLÜ R² ZORUNLU
Her model için **train_r2 / val_r2 / test_r2 + gap=(max−min)** raporlanır (tek skor YASAK). Uygunsa
interp_cv ± std ve extrap_cv. Reproduce'da: **saklı TRUBA üçlüsü vs honest reproduce üçlüsü** yan yana.
(metric-recomputer üçlü-kolon + gap deseni; ND-PATTERN-12: honest = train-only, deployment-PKL değil.)

## Yeniden-üretilecek BAŞARILI set (yeni Excel'den — hepsi değil)
**AI ağaç CV-tutarlı (8 MM):** RF, AZS, MM_ALL_S80 varyantları (cv_test≈0.53–0.61).
**ANFIS kati-tutarlı (5):** QM bell-grid AZS (test 0.644); QM gaussian-subclust ZB2EMCS (0.636) + AZB2EMCS
(0.543); MM gaussian-subclust AZSNNNP (0.765) + AZMCBEPA (0.540).

## Adımlar
### A0 — ANFIS lokal smoke-test  [İLK — pipeline doğru çalışıyor mu?]
1 ANFIS config'i lokalde (.venv) koş. "No valid training data" bug lokalde de var mı? PFAZ3 modülü
çalışıyor mu? Sonuç: ANFIS reproduce mümkün mü (A2 buna bağlı). retrain-runner görevi.

### A1 — AI ağaç 8 MM honest reproduce
G0-D yöntemi (train-only, seed 42). Her model: saklı triple vs honest triple + gap. Pipeline doğruluğu.

### A2 — ANFIS 5 model lokal reproduce
A0 geçerse: 5 kati-tutarlı ANFIS'i lokalde yeniden eğit; saklı TRUBA triple ile karşılaştır.
ANFIS sayıları + pipeline doğrulanır.

### A3 — VERİ-ANALİSTİ DATASET MÜDAHALESİ (Kemal direktifi — kapsamlı)
Başarılı modellerin **skorlarına göre dataset'leri analiz et, müdahale et.** Kontrol-deney:
yeni dataset'le eğitilen model AYNI dataset'le de eğitilebilir (kontrol). Hedef-bazlı en iyi ~10 model uygun.
Yeni dataset üretilirse **CSV + XLSX** (kimlik xlsx, A8). Tüm değişiklikler raporlanır.

**Veri-analisti kontrol listesi (master + agent kapsamlı inceler):**
1. **Split dağılım dengesi:** test'te aşırı hafif çekirdek var mı? Kütle bölgesi (A≤40/40-90/90-150/150-200/>200)
   × hedef-büyüklük × işaret stratifikasyonu. Test, train dağılımını temsil ediyor mu?
2. **Train/test hedef-aralık (ekstrapolasyon kontrolü):** test'te train'in görmediği "uçuk" hedef değerleri
   var mı? (test target ⊆ train target range olmalı; aksi halde ekstrapolasyon → düşük R²). Per-target.
3. **Outlier/aşırı hedef değerleri:** her hedefte |MM|/|QM| uç değerler (ör. QM>3 lantanidler) split'lere
   dengeli mi? Tek uç nokta test R²'yi taşıyor mu (G0-D Lu168 gibi)?
4. **Sabit/yararsız feature:** TÜM çekirdek odd-odd → `odd_odd_indicator` SABİT (var=0, at). PARITY/diğer
   düşük-varyans feature kontrol.
5. **Covariate shift:** feature dağılımı train vs test kayması (özellikle β₂, SPIN).
6. **Sızıntı/duplikasyon:** split'ler arası aynı/çok-yakın çekirdek; Q0_intrinsic/schmidt/(β₂ QM'de artık MEŞRU — T7).
7. **Örneklem yeterliliği:** val/test n=15 kırılgan → CV-temelli rapor (T1).
8. **Çekirdek flagging (A2-etiği):** SADECE fiziksel-gerekçeli outlier (diagnostician: Lu168/Au184/Tm156…);
   her biri belgeli + **çekirdek başına Kemal onayı**; SESSİZ çıkarma YOK.

**Yöntem:** retrain-runner (eğitim) + nucleus-diagnostician/master (dataset analizi) + master doğrulama.
Yeni dataset = stratified split (dağılım-kontrollü), CSV+XLSX, metadata.json. Honest train-only triple R².

## Onay kapıları (KURAL 29)
- [x] A0→A1→A2 başlat (Kemal 2026-06-04).
- [ ] A3 dataset müdahalesi: analiz serbest; YENİ dataset üretimi + yeniden-eğitim Kemal onayı.
- [ ] Çekirdek flagging: çekirdek başına Kemal onayı.
- [ ] Sonra GÖREV 0-B Optuna (doğrulanmış temel üzerine).

## Çıktı + rapor
`scripts/g0a_outputs/` (CSV/JSON), `GOREV-0A-REPRO-SONUC.md` (triple R² tablolar, saklı vs honest,
dataset analiz bulguları, yapılan müdahaleler). Tüm değişiklikler raporlanır (Kemal direktifi).

*Plan v1 | 2026-06-04 | Master. Kemal onayı: A0→A1→A2 başla.*
