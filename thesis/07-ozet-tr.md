# ÖZET

Çekirdek manyetik momenti (μ) ve elektrik kuadrupol momenti (Q),
nükleon dağılımının uzaysal ve spin yapısına ilişkin doğrudan
gözlemlenebilir niceliklerdir; ancak odd-odd çekirdekler için iki valens
nükleonun bağlanması nedeniyle klasik Schmidt yaklaşımı doğrudan
uygulanamamakta ve literatürde sistematik bir makine öğrenmesi
karşılaştırması bulunmamaktadır. Söz konusu tez, Z%2=1 ∧ N%2=1
koşulunu sağlayan 267 odd-odd çekirdek için manyetik ve kuadrupol
momentin sistematik tahminine yönelik ilk kapsamlı yapay zekâ ve uyarlamalı
sinirsel-bulanık çıkarım sistemi (ANFIS) kıyaslamasını sunmaktadır.

Yarı-deneysel kütle formülü, Woods-Saxon, Nilsson ve kabuk modeline
dayanan 75 fiziksel özellik mühendisliği ile 34 öznitelik kombinasyonu
ve 1472 veri seti varyantı üretilmiş; rastgele orman (RF), XGBoost ve
sekiz ANFIS yapılandırması 5-kat çapraz doğrulama altında eğitilmiştir.
Topluluk öğrenmesi (PFAZ7), Optuna TPE tabanlı AutoML (PFAZ13) ve
tekrarlı ölçümlü tek yönlü ANOVA dahil olmak üzere istatistiksel
değerlendirme katmanları pipeline'a bütünleşik biçimde yerleştirilmiştir.

Bireysel düzeyde en iyi manyetik moment modeli XGBoost val R²=0,8379;
en iyi kuadrupol moment modeli RF val R²=0,9138 değerine ulaşmıştır.
QM topluluk modeli stacking_GBM_meta R²=0,8886 ve RMSE=0,415 barn ile
bireysel modellere kıyasla tutarlı bir varyans açıklama kazancı
sağlamıştır. Manyetik moment topluluk değeri R²=−3,18 olarak elde edilmiş;
söz konusu sonuç bir başarısızlık değil, dataset-arası top-N
ensemble seçiminin küçük veri rejimindeki sınırını ortaya koyan
metodolojik bir keşif olarak yorumlanmıştır. RF ve XGBoost arasındaki
fark ANOVA p=0,0015 düzeyinde anlamlı bulunmuş; AutoML döngüsü
yapay zekâ modellerinin %79'unu ve ANFIS modellerinin %50'sini
iyileştirmiştir. Söz konusu çalışma odd-odd çekirdekler için ilk
sistematik ML+ANFIS kıyaslamasını ve bilinmeyen çekirdek tahmin
çerçevesini (942 model-veri seti kombinasyonu) ortaya koymakta;
gelecek araştırmalar için odd-odd Schmidt-eşdeğeri öznitelik tasarımına
yön göstermektedir.

**Anahtar Kelimeler:** ANFIS, kuadrupol moment, makine öğrenmesi, manyetik moment, nükleer moment tahmini, odd-odd çekirdekler, topluluk öğrenmesi
