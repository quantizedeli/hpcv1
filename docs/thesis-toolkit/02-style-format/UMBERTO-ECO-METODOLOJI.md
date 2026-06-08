# UMBERTO ECO METODOLOJİSİ
## "Tez Nasıl Yazılır" — pratik özet, tez yazımı için

> **Kaynak:** Eco, U., *Come si fa una tesi di laurea* (1977) — Türkçe çevirisi *Tez Nasıl Yazılır*
> **Hedef:** SAÜ doktora tezi yazımı, son 24 saatlik aşama
> **Versiyon:** v1.0 (2026-05-21)

---

## 1. Eco'nun temel kuralı

> **"İyi bir tez, yapılan işin sınırlarını açıkça çizen tezdir."**

Yani: konuyu **dar tut**, derine in. Geniş konu yüzeysel kalır.

**Bu teze uyarlaması:**
- ❌ "Yapay zekâ ile nükleer fizik" — çok geniş
- ✅ "Tek-tek çekirdekler için ML ile manyetik ve kuadrupol moment tahmini" — dar + derin

Bu tez **zaten dar tutulmuş**. Kullanıldı.

---

## 2. Beş Eco kuralı

### Kural 1: Konu ulaşılabilir olmalı

Eco der ki: "Doktora tezini başka bir doktora tezi yapmak için yazma."

Bu tez için kontrol:
- ✅ 267 çekirdek veri seti elinde (Stone derlemesi + Yakut grubu)
- ✅ Pipeline çalışıyor (Sprint 17 tamamlandı)
- ✅ Sonuçlar üretildi
- ✅ Literatür var (Yuan 2021 + Stone 2024 + SAÜ Yakut grubu)

**Hiçbir veri/sonuç eksik değil.** Yaz.

### Kural 2: Kaynaklar erişilebilir olmalı

Eco der ki: "İndirgeyemediğin kaynakları atıf yapma."

Bu tez için:
- ✅ Snapshot tüm xlsx + LaTeX + PNG/HTML elinde
- ✅ Yuan 2021 makalesi: DOI doğrulandı, IHEP arşivinde açık erişim
- ✅ Stone 2024: SpringerLink (SAÜ kütüphane erişimi)
- ⚠ Karthein 2024: Nature Physics, paywall — Agent F arXiv versiyonu bulacak

**Agent F'in sorumluluğu:** Her atıfta bulunduğun kaynağa **erişim sağla**. Erişemiyorsan atıf yapma.

### Kural 3: Kaynaklar kullanılabilir olmalı

Eco der ki: "Bilmediğin dilde yazılmış kaynaklara atıf yapma — özet yetersiz."

Bu tez için kontrol:
- ✅ İngilizce kaynaklar — okuyup atıf yapabiliyorsun (Kemal seviyesi yeterli)
- ✅ Türkçe kaynaklar (SAÜ Yakut grubu) — anadil
- ❌ Almanca / Rusça kaynaklar — Eco'ya göre **özet üzerinden atıf YAPMA**

Schmidt 1937 (Almanca, Z. Phys.) ve Kuliev-Pyatov 1969 (Rusça orijinal) — bu iki kaynak için **İngilizce ikincil kaynak** kullan:
- Schmidt için → Bohr-Mottelson Vol. I (İngilizce, Schmidt'in özetini içerir)
- Kuliev-Pyatov için → Sarıbaş 2020 tezi (Türkçe) veya başka SAÜ Türkçe kaynak

### Kural 4: Çalışma plan + yöntem belirle

Eco der ki: "İlk gün yaz: ne yapacağım, hangi sırayla, hangi süre içinde?"

Bu tez için:
- ✅ Plan v2 hazır (`THESIS-PLAN-v2.md`)
- ✅ Karar matrisi hazır (Hakan hoca cevabı sonrası)
- ✅ Zaman planı hazır (saat saat 22 Mayıs)

### Kural 5: Daima fikir kartları tut

Eco der ki: "Her kitap için bir kart hazırla: yazar, başlık, ana iddiası, senin notun."

Modern karşılığı: **`citations-log-v2.md`** (Agent F üretiyor).

Her atıf için:
```
Yazar: Yuan, Z., Tian, D., Li, J., Niu, Z.M.
Yıl: 2021
Başlık: Magnetic moment predictions of odd-A nuclei with BNN
Dergi: Chinese Physics C 45(12), 124107
DOI: 10.1088/1674-1137/ac28f9
Ana iddia: BNN-I4 (Z, N, I, μ_Schmidt) input ile odd-A MM rms 0.036 μ_N
Bizim ilişkimiz: BU TEZ ODD-ODD'A genişletir; Schmidt eksiği bu makale ile gerekçelendirilir.
Notum: Yuan'ın 448 odd-A vs bizim 267 odd-odd örneklem farkı kritik.
        Schmidt onların ana güç; bizde Schmidt yok = sınırlama (Bölüm 6.3).
Atıf yapılacak bölümler: 1.3, 2.3, 6.3, 7.2
```

---

## 3. Pratik Eco ipuçları (tez yazım anı için)

### 3.1 Yazım sırası

Eco der ki: "Sondan başla."

**Önerilen sıra (Eco):**
1. Önce **Sonuç bölümünü** kabaca yaz → bilirsin nereye varmak istiyorsun
2. Sonra **Bulgular** → veri elinde
3. Sonra **Yöntem** → bulguları üretmek için ne yaptın
4. Sonra **Tartışma** → bulguları yorumla
5. Sonra **Literatür** → kendi konumlamana göre
6. EN SON **Giriş** → en zor bölüm, son yaz
7. EN EN SON **Özet/Abstract** → her şey bitince

**Bu tez için durum:** §1 Giriş **zaten yazıldı** (Claude Desktop, bu sohbet). Eco'ya uygun değil ama hoca toplantısı için lazım. **Düzeltme:** Giriş **revize edilecek** her şey bitince.

### 3.2 Bölüm uzunluk dengesi

Eco der ki: "Tezin bölümleri eşit ağırlıkta olmalı."

Bu tez için kontrol:
| Bölüm | Hedef sayfa | Eco oranı (toplam %) |
|---|---|---|
| 1 Giriş | 8-12 | ~10% |
| 2 Literatür | 15-25 | ~20% |
| 3 Yöntem | 25-40 | ~30% |
| 4 Uygulama | 8-15 | ~10% |
| 5 Bulgular | 15-25 | ~20% |
| 6 Tartışma | 8-15 | ~7% |
| 7 Sonuç | 5-8 | ~3% |

**Eco uyarısı:** Eğer Bölüm 3 + 5 (Yöntem + Bulgular) **>%60** olursa = teknik rapor. Eğer Bölüm 1 + 2 + 6 + 7 (Giriş + Literatür + Tartışma + Sonuç) **>%60** olursa = teorik tez. Bu tez için **dengeli** hedef ~%50/%50.

### 3.3 Cümle yapımı (Eco'nun ünlü kuralı)

Eco der ki: **"Anladığı dilde yaz. 'Bu' sözcüğünü cümlenin başına koymak için kullanma."**

```
❌ "Bu yöntem etkilidir. Bu nedenle uygulanmıştır."
✅ "Yöntem etkilidir; bu nedenle uygulanmıştır."
✅ "Söz konusu yöntem etkilidir. Uygulanma gerekçesi de buradan kaynaklanır."
```

**academic-shield v2 §3.3 zaten bu kuralı kontrol ediyor.**

### 3.4 Atıf yapma sanatı

Eco der ki: "Atıfları **diyaloga** dönüştür."

```
❌ "Yuan ve ark. (2021) MM tahmini yaptı."
✅ "Yuan ve ark. (2021), odd-A çekirdekler için MM tahmininde Schmidt değerinin
    girdi katmanında bulunmasının kritik olduğunu raporlamıştır; bu sonuç, mevcut
    çalışmanın odd-odd çekirdekler için Schmidt eşdeğeri özelliğinin gelecek
    çalışma kapsamına alınmasını gerekçelendirmektedir."
```

Atıf "ödev" değil, **konuşma**. Onu konuya sok.

### 3.5 Kalite vs miktar

Eco der ki: "Az kaynak gerçekten oku; çok kaynak gerçekten okumadan atıfta bulunma."

Bu tez için:
- ✅ ~80 atıf hedefi (Bölüm 2 + Bölüm 6 + Bölüm 1)
- Bunlardan **20-25 tanesi DERIN okunmuş** (Yuan 2021, Stone 2024 vs)
- Diğerleri yüzeysel atıf (genel başlık + sonuç bilgisi yeter)

**Eco uyarısı:** Atıf yaptığın 80 kaynaktan **EN AZ 15-20'sinin tam metnine** sahip ol. Agent F bunu indirme görevini üstleniyor.

### 3.6 Yazım disiplini

Eco der ki: "Her gün belirli saat aralığında yaz. Sürdürülebilir tempo bul."

Bu teze uygulanması:
- Şu an **22 saat süren tek seans** içindeyiz. Eco onaylamazdı.
- **Aslında olması gereken:** Sprint 13-14 sırasında günde 2-3 saat tez yazımı.
- **Mevcut çare:** Claude Code'a paralel iş yaptırarak verimliliği artır.

---

## 4. Tezde **kaçınılması** gereken Eco-tipi hatalar

### 4.1 "Konu sunum" (Eco'nun nefret ettiği)

```
❌ "Yapay zekâ son yıllarda çok popüler olmuştur..."
❌ "Nükleer fizik insanlık için çok önemlidir..."
```

Tez **kendi konusunu kanıtlamak için yazılmaz** — okuyucu konunun önemli olduğunu zaten varsayar. Doğrudan içeriğe gir.

### 4.2 Aşırı dipnot

```
❌ Cümle başına 4-5 dipnot
```

Dipnot **konu dışı bilgi** içindir (kısa açıklama, türetilmiş kavram). **Atıf değildir.**

### 4.3 Bibliografi şişirme

```
❌ Tezde geçen 80 atıfa karşılık kaynakçada 200 kaynak.
```

Kaynakçada sadece **atıf yapılan** kaynaklar olmalı (Eco kuralı). Atıf yapmadığın kaynak = orada olmamalı.

### 4.4 Çift dilli karışıklık

Eco der ki: "Bir dilde yaz."

```
❌ "Random Forest yöntemi bu çalışmada employed edilmiştir."
✅ "Random Forest yöntemi bu çalışmada kullanılmıştır."
```

Random Forest, XGBoost gibi **terim olarak yerleşmiş** kelimeler (Türkçe karşılığı kaba geliyor) İngilizce kalabilir. Ama "employ", "utilize" gibi fiiller TÜRKÇE.

---

## 5. Chapter Writer Kuralları (pratik yazım rehberi)

Aşağıdaki kurallar, Chapter Writer subagent'ları (B, C, D, E, H, I, J) tarafından
HARFİYEN uygulanır. Eco'nun §1–§4'teki ilkeleri burada operasyonel kontrol listesine
dönüştürülmüştür.

### 5.1 Kaynak kullanımı (Eco Kural 2 + 5 uyarlaması)

- Her iddia için kaynak; kaynaksız iddia kabul edilmez.
- Birincil kaynağa gidilir: özgün makale (Phys. Rev., Nucl. Phys. A) birincil; review
  (Rev. Mod. Phys., Eur. Phys. J.) ikincil. Mümkün olduğunda birincil kullanılır.
- Aynı iddia için 3'ten fazla kaynak listelenmez; en güçlü iki kaynak yeterlidir.
- Atıf yapılan kaynağın en az **özet + sonuç bölümü** okunmuş olmalıdır. Okunmamış
  kaynak `citations-log-v2.md` içinde "yüzeysel" işareti taşır.
- Schmidt 1937, Kuliev–Pyatov 1969 gibi Almanca/Rusça birincil kaynaklar için
  İngilizce/Türkçe ikincil kaynak (Bohr–Mottelson, Sarıbaş 2020) referans alınır.

### 5.2 Cümle ve paragraf disiplini

- Her paragraf **tek ana fikir** içerir. İkinci fikir → yeni paragraf.
- Paragraf başı cümlesi (topic sentence) paragrafın özetidir; sonraki cümleler bu
  iddiayı kanıtlar, örnekler veya çürütür.
- "Bu" sözcüğü cümle başında yasaktır (Eco §3.3). Alternatifler:
  "Söz konusu", "İlgili", "Adı geçen", "Bahsi geçen", "Anılan model".
- Pasif/aktif geçişler bilinçli yapılır; bir paragraf içinde 3'ten fazla pasif çatı
  yan yana gelmez.
- Geçiş kelimeleri yerinde kullanılır: "Bu bağlamda", "Öte yandan", "Buna ek olarak",
  "Ne var ki", "Söz konusu sonuca karşın".

### 5.3 Atıfların diyaloga dönüşmesi (Eco §3.4)

Atıf bir referans listesi öğesi değil, **akademik konuşmanın** bir parçasıdır. Kalıp:

```
[Yazar yıl], [iddia/sonuç] raporlar; mevcut çalışma [farklılık/uzantı] yönüyle
ayrışır. [Ortak/karşıt bulgu], [bu tezin Bölüm X.Y'sindeki sonuç] ile [tutarlı /
çelişen / tamamlayıcı] bir tablo sunar.
```

Tek satırlık "Yuan ve ark. (2021) MM tahmini yaptı" tipi cümle reddedilir.

### 5.4 Terminoloji tutarlılığı (zorunlu sözlük)

Bir kavram, tez boyunca **tek bir** Türkçe karşılıkla geçer. İlk geçişte İngilizcesi
parantezde verilir; sonraki geçişlerde Türkçe form kullanılır.

| Türkçe (zorunlu) | İngilizce (ilk geçişte) | Sembol/Birim |
|---|---|---|
| manyetik moment | magnetic moment | μ, μ_N |
| kuadrupol moment | quadrupole moment | Q, barn (b) |
| odd-odd çekirdek | odd-odd nucleus | Z, N tek |
| tek-A çekirdek | odd-A nucleus | A tek |
| makine öğrenmesi | machine learning (ML) | — |
| derin sinir ağı | deep neural network (DNN) | — |
| Bayes sinir ağı | Bayesian neural network (BNN) | — |
| rastgele orman | random forest (RF) | — |
| gradyan artırma | gradient boosting (XGBoost) | — |
| özellik seti | feature set | FS |
| anomali tespiti | anomaly detection | IQR, IsoForest |
| çapraz doğrulama | cross-validation | 5-fold CV |
| determinasyon katsayısı | coefficient of determination | R² |
| kök ortalama kare hata | root mean squared error | RMSE |

**Yasak karışımlar:** "Random Forest yöntemi employ edildi", "trained edildi",
"feature importance hesaplandı" (→ "özellik önemi hesaplandı").

### 5.5 Sayısal değer disiplini

- **Ondalık ayraç:** virgül (Türkçe tez standardı): `R² = 0,8886` (DOĞRU),
  `R² = 0.8886` (YANLIŞ — sadece kod blokları ve İngilizce abstract istisna).
- **Binlik ayraç:** boşluk veya hiç; nokta KULLANILMAZ: `5 000 deneme`, `1 267`
  (DOĞRU), `5.000 deneme` (YANLIŞ — bin değil beş anlamına gelir).
- **Birim ile sayı arası:** **dar boşluk** (`\,` LaTeX'te): `0{,}838\,\mu_N`,
  `1{,}5\,\mathrm{barn}`, `41{,}0\,\mathrm{MeV}`.
- **Yüzde:** `\%65{,}3` (LaTeX `\%` ile kaçışlanır).
- **Belirsizlik:** `0{,}838 \pm 0{,}042\,\mu_N` (ondalık virgül, dar boşluk).
- **Kanon sözlük:** `THESIS-RESEARCH-NOTES.md §4` sayısal değer sözlüğü
  başvuru kaynağıdır; çelişki halinde §4 kazanır.

### 5.6 Şekil, tablo, denklem referans kalıpları

- **Şekil:** önce numara, sonra yorum:
  - "Şekil 5.3'te görüldüğü üzere, RF modellerinin test R² değerleri 0,85
    civarında yoğunlaşmaktadır."
  - "MM tahmin hatasının dağılımı Şekil 5.4'te sunulmuştur."
- **Tablo:** pasif veya nominal yapı tercih edilir:
  - "Tablo 5.1'de özetlenen 36 veri seti varyantı..."
  - "En iyi 25 model konfigürasyonu Tablo 6.2'de listelenmiştir."
- **Denklem:** "Eşitlik (3.4)" veya "Denklem (3.4)" (tez boyunca **tek form** seçilir;
  bu çalışmada **Denklem (X.Y)** kanon).
- **İleriye/geriye referans:** "Bölüm 6.3'te tartışılacağı üzere..." (ileri),
  "Bölüm 4.2'de tanımlanan SEMF özellikleri..." (geri).
- **Kaçınılacak ifade:** "yukarıdaki şekil", "aşağıdaki tablo" — sayfa kırılması
  bunları geçersiz kılar; **daima numarayla** referans verilir.

### 5.7 Dipnot disiplini (Eco §4.2 uyarlaması)

- Dipnot **atıf için kullanılmaz** — atıflar yazar-yıl sistemiyle metin içi verilir
  (örn. Yuan ve ark., 2021).
- Dipnot yalnız üç durumda kullanılır:
  1. Konu dışı kısa açıklama (terim türetimi, tarihsel not).
  2. Birincil kaynağa erişim notu ("İngilizce çevirisi Bohr–Mottelson 1969'da
     yeniden basılmıştır").
  3. Veri/kod konumu ("İlgili veri seti `outputs/generated_datasets/` altındadır").
- Bir sayfada **3'ten fazla dipnot** uyarı işaretidir; içerik metne taşınmalıdır.
- Cümle sonunda **birden fazla dipnot numarası yan yana gelmez** (Eco hatası 4.2).

### 5.8 Kart sistemi ile yazım akışı (Eco Kural 5 operasyonu)

Her Chapter Writer, paragraf yazmadan önce ilgili kaynak için
`citations-log-v2.md` kartını açar ve şu beş alanı doğrular:

1. **Yazar / yıl / dergi / DOI** — eksik alan varsa Agent F'e iletilir, paragraf
   beklemeye alınır.
2. **Ana iddia** — tek cümlede.
3. **Bizim ilişkimiz** — bu tez bu kaynağı nasıl kullanıyor / nereden ayrışıyor.
4. **Notum** — Chapter Writer'ın yorumu (1–2 cümle).
5. **Atıf yapılacak bölümler** — hangi bölüm/altbölümde geçecek.

Kart eksikse → kaynak **atıf yapılmaz**. Eco kuralı gereği "indirgeyemediğin kaynağa
atıf yok".

### 5.9 Hızlı kontrol listesi (paragraf bitince)

- [ ] Paragraf tek ana fikir içeriyor mu?
- [ ] Cümle başında "Bu" var mı? (varsa düzelt)
- [ ] Atıflar yazar-yıl formatında ve `citations-log-v2.md`'de kartlı mı?
- [ ] Sayısal değerler ondalık virgül + dar boşluk + birim ile yazılmış mı?
- [ ] Terminoloji §5.4 sözlüğüne uygun mu?
- [ ] Şekil/tablo referansları numara-önce kalıbında mı?
- [ ] Dipnot 3'ün altında mı ve atıf içermiyor mu?
- [ ] Pasif çatı 3'ün altında mı?

---

## 6. Hızlı uygulanabilir Eco tarifi (özet)

**Tez yazımının son 24 saatinde:**

1. **TEZ KARTLARI:** `citations-log-v2.md` her kaynak için 5 satır not (Eco kart sistemi).
2. **YAPI:** `THESIS-PLAN-v2.md` 7-bölüm yapısı (Eco önerir: 5-7 bölüm).
3. **YAZIM SIRASI:** Sondan başa — bu çalışma için son bölümler önce.
4. **KALİTE:** Atıf yaptığın her kaynağı **gerçekten oku** (en azından özet + sonuç).
5. **STİL:** "Bu" başlama yasağı, paragraf içi tekrar kontrolü (academic-shield Mod B).
6. **DİL:** Türkçe ağırlıklı, yabancı terim ilk geçişte çift gösterim.
7. **DENGE:** Bölüm uzunluk dengesi (§3.2'deki Eco oranı).

---

## 7. Kullanım

Claude Code çağrısında:
```
"Bölüm 6 Tartışma yazılacak. Eco metodolojisi §3.4 (atıf diyalog) ve
§4.1 (konu sunum yasağı) kurallarına dikkat et. atıf-cümle dönüşümü
yap, doğrudan iddia + kanıt + tartışma akışı kur."
```

---

## 8. Eco'dan tek cümlelik özet

> **"Tez, küçük bir alanda, sınırları çizilmiş bir konuda, eldeki kaynaklarla, ulaşılabilir bir hedefe yönelik, sürdürülebilir bir tempoyla yazılan, dürüst bir çalışmadır."**

Bu tez:
- ✅ Küçük alan: nükleer moment tahmini
- ✅ Sınırlı konu: odd-odd çekirdekler için ML+ANFIS
- ✅ Eldeki kaynaklar: snapshot + Yuan 2021 + Stone + SAÜ Yakut grubu
- ✅ Ulaşılabilir hedef: 267 çekirdek, 942 model, MM/QM benchmark
- ⚠ Sürdürülebilir tempo: 22 saatlik son sprint hatalı, ama kabul edilebilir
- ✅ Dürüst çalışma: olumsuz bulgu (MM -3.18) dahil raporlanıyor

**Eco onaylar.**

---

*v1.1 | 2026-05-21 | Tez yazımının pratik metodoloji rehberi (§5 Chapter Writer Kuralları eklendi)*
