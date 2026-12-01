# ENGINE_SPEC.md — DURU-motoru veri sözleşmesi (TEK DOĞRU KAYNAK)

> Bu dosya, tüm DURU-engine derslerinin (nask, economi, wiskunde, spelling, geschiedenis
> ve gelecekteki HAVO 3 dersleri) paylaştığı **veri sözleşmesinin kanonik kaynağıdır**.
> Her dersin kendi `SPEC.md`'i bu dosyaya işaret eder; sözleşme burada değişir, orada değil.
>
> **Dil kuralı:** Tüm öğrenci-içeriği (theorie, sorular, uitleg, geri bildirim) **Flamancadır**.
> Ondalık ayraç metinlerde **virgül** (13,4 m/s · € 21,50). Kod tanımlayıcıları İngilizce/Flamanca.

## Teknoloji sınırları (değişmez)
- **Saf HTML/CSS/JS. Build yok, bağımlılık yok, framework yok.** ES5/ES6.
- **ES module KULLANMA** — `file://` üzerinde CORS'tan patlar. Bunun yerine global `window.DURU`
  nesnesi + sıralı `<script>` yüklemesi.
- Her veri dosyası **tek bir `register`/`registerExamen` çağrısı** içerir; import/export yok.

## Script yükleme sırası (her `index.html`) — BOZMA
`register`/`registerExamen` fonksiyonları, data dosyaları çalışmadan ÖNCE var olmalı:
1. `js/bootstrap.js` → `window.DURU`, `DURU.register`, `DURU.hoofdstukken`, `DURU.onderwerpen`
2. `js/exams.js`    → `DURU.registerExamen`, `DURU.examens`, sınav motoru
3. `js/data/examen_*.js` (proeftoetsen)
4. `js/data/h*_*.js` / `sp_*.js` (onderwerpen)
5. `js/engine.js`   → **EN SON**; `DOMContentLoaded`'da `renderHome()`

## Sözleşme 1 — Onderwerp (oefenquiz) · `DURU.register({...})`
```js
DURU.register({
  id: "h4-1-begrippen",        // KARARLI benzersiz id; oefen-ilerleme anahtarı. Değiştirme.
  hoofdstuk: 4,                // number — konuları gruplar (DURU.onderwerpenVan(nr) filtreler)
  paragraaf: "4.1",            // string
  titel: "Begrippen 4.1 — ...",
  korteUitleg: "Anasayfa kartı için 1 cümle.",
  icoon: "🔑",                 // tek emoji
  theorie: "<p>...HTML string...</p>",   // konu anlatımı (CSS sınıfları aşağıda)
  vragen: [ /* soru nesneleri */ ]
});
```

## Sözleşme 2 — Proeftoets (sınav) · `DURU.registerExamen({...})`
```js
DURU.registerExamen({
  id: "ex-geschiedenis-66",    // KARARLI — kayıtlı skor geçmişinin anahtarı. ASLA yeniden adlandırma.
  hoofdstuk: 4,                // number — ZORUNLU. Manifest'in tek kaynağı; bkz. uyarı ↓
  titel: "Proeftoets — ...",
  vak: "Geschiedenis · H4 (4.1)",
  icoon: "⚔️",
  duurMin: 20,                 // geri sayım dakikası
  vragen: [ /* soru nesneleri */ ]
});
```
**⚠️ `hoofdstuk` alanı zorunludur.** `tools/build_hoofdstukken.js` yalnız bu alandan
`js/hoofdstukken.js` manifestini üretir; alan yoksa sınav manifest'e **hiç girmez** ve dashboard'larda
"Overige toetsen"e düşer. **Id'den hoofdstuk çıkarma:** `ex-h3-<vak>-N` içindeki `h3` NIVEAU'dur
(HAVO 3), hoofdstuk değil — id'ye bakan her regex yanlıştır.
Değer `bootstrap.js`'teki `DURU.hoofdstukken`'de **gerçekten tanımlı** bir `nr` olmalı; tanımlı
değilse build uyarı verir. Ünitesi henüz belli olmayan bir sınava numara **uydurma** — alanı boş
bırak, "Overige toetsen"e düşsün (ör. `nederlands` / `maatschappijleer` smoke-test'leri).
Kitapta olmayan bir ünite (ör. önceki yılın tekrarı) `DURU.hoofdstukken`'de `label` alır: `{ nr: 90, label: "Herhaling MAVO 2", titel: "Statistiek" }`.
Sitede "Hoofdstuk 90" yerine label görünür (`DURU.hfNaam`, hub'da `DURU_HF.kort`); `nr` yalnız sayısal anahtardır.

## Soru tipleri
Oefen soruları ek `niveau` (zorluk 1–3) taşır; sınav soruları taşımaz. Her soruya opsiyonel
`figuur:"<svg ...>"` eklenebilir (inline SVG, `width="100%"` + `viewBox`, ~440px genişlik).

| type | nerede | `antwoord` | notlar |
|---|---|---|---|
| `mc` | oefen + sınav | 0-tabanlı **index** | `opties:[...]` şart; sınavda gösterim sırası her denemede karışır |
| `waaronwaar` | oefen + sınav | **boolean** | doğru/yanlış |
| `invoer` | sadece oefen | **string** | `"|"` = kabul edilen yazımlar; opsiyonel `eenheid`, `tolerantie`, `figuur` |
| `invul` | sadece sınav | **string** | `"|"` = kabul edilen yazımlar |
| `open` | sadece sınav | — | `sleutelwoorden:["a/alt","b"]`, `minTreffers:1`, `modelantwoord` |

```js
{ type:"mc", niveau:1, vraag:"...", opties:["A","B","C","D"], antwoord:0, uitleg:"...", hint:"..." }
{ type:"waaronwaar", vraag:"...", antwoord:true, uitleg:"Waar. ..." }
{ type:"invoer", niveau:1, vraag:"...", antwoord:"wereldoorlog|een wereldoorlog", uitleg:"..." }
{ type:"invul", vraag:"...", antwoord:"mobilisatie|mobiliseren", uitleg:"..." }
{ type:"open", vraag:"...", sleutelwoorden:["gemeente/de gemeente","rijk"], minTreffers:1,
               modelantwoord:"...", uitleg:"..." }
```
**Cevap denetimi:** `invoer` (oefen, `engine.js`) **önce** `"|"` alternatiflerinden biriyle birebir metin
eşleşmesi aranır (2026-09-13'ten beri — yoksa `parseFloat("1.000")` = 1 olur ve `"1000|1.000"` sorusunda
doğru yazılmış "1.000" reddedilirdi); metin karşılaştırmasında kıvrık apostrof (’) = düz ('), sondaki
`. ! ? ; :` sayılmaz ("amuse-toi bien" = "amuse-toi bien!"). Eşleşme yoksa sayısal karşılaştırma
(`parseFloat`, `tolerantie` ya da `max(|beklenen|*0.02, 0.01)`), sayısal değilse normalize edilmiş tam eşleşme.
**Sınavda HTML:** `vraag` HTML'dir; `opties`/`modelantwoord` escape edilir. İstisna (2026-11-22): scheikunde + natuurkunde
(`escInhoud`) ve veli incelemesi (`escapeInhoud`) çıplak `<sub>`/`<sup>`'a izin verir. Yeni içerikte şıkta Unicode (H₂O, m³) kullan.

**Sınavda mc şık sırası** (`exams.js → optieVolgorde`, 2026-09-13): her denemede karıştırılır; `antwoorden`
ve `beoordelingen` **orijinal index**'le saklanır, review şık metnini gösterir → eski denemeler etkilenmez.
Şıkları birbirine/konuma atıf yapan sorular ("geen van beide", "alle bovenstaande") sabit kalır.
`invul` (sınav, `exams.js → invulGoed`, 2026-09-12'den beri): `"|"` alternatiflerinden **sayı (+ eenheid)**
olanlar (`15`, `2,0 m/s²`, `9%`) öğrencinin yazdığı ilk sayıyla sayısal karşılaştırılır; tolerans
`tolerantie` ya da **son verilen ondalığın yarım birimi** (`12,5` → ±0,05, `1914` → ±0,5 — yıllarda %2 kuralı
±38 yıl verirdi). `16.000` binlik, `1,5` ondalık okunur. Metin alternatifleri eskisi gibi normalize + alt-dizi.
Eskiden `invul` tamamen alt-diziydi: cevap `2` iken `12` ve `0,2` de doğru sayılıyordu.
**`exact: true` (`havo3/nederlands/js/exams.js` 2026-11-04, `havo3/frans/js/exams.js` 2026-12-01):** `invul` sorusunda opsiyonel alan. Varsa yalnız
normalize edilmiş **tam eşleşme** doğru sayılır (alt-dizi yok). Spelling soruları için: alt-dizi kuralıyla `vind` cevabında `vindt`,
`gedownload` cevabında `gedownloadt` de doğru sayılıyordu. Alanı olmayan eski sorular eskisi gibi değerlendirilir.
**Kesir (yalnız `havo3/wiskunde/js/exams.js`, 2026-10-15):** öğrencinin `3/2`, `−3/4` yazdığı değer bölünerek okunur
(1,5 / −0,75). Sonlanmayan değerde anahtar `"2/3|0,67"` (kesir tam, ondalık ±0,005). `15 m/s` gibi birimler etkilenmez.
**Sınavda opsiyonel `paragraaf`** (natuurkunde H1'den beri): `"1.3"` gibi paragraf, `"mix"` (birden çok
paragraf) ya da `"eind"` (hoofdstuk eindtoets). Ders sitesi testleri bununla gruplar; id'den çıkarılmaz.
**Kullanılmış bir sınav id'sinin içeriğini değiştirme** — geçmiş `examId` + soru sırasıyla saklanır.
**`invul` sorusunda cevabı `[köşeli parantez]` ile soruya yazma** — motor onu boşluğa çevirmez; boşluk `____`.
**LaTeX yazma** — KaTeX/MathJax yüklü değil; `F<sub>res</sub>`, `m/s²`, `Δv` gibi düz metin/HTML kullan.
`open`: tüm sleutelwoorden bulunursa "goed", `>= minTreffers` "deels" (yine 1 puan), yoksa "fout".
`/` bir sleutel için alternatif yazımlardır — **bir alternatifin içinde `/` olamaz** (`"1/f = 1/v"` → `"1"`,
`"f = 1"`, `"v"` diye bölünür). Eşleştirme: öğrenci metni ve anahtar `normaliseer`'dan geçer (küçük harf,
`.,;:!?'"()` → boşluk; yani `"2,0"` → `"2 0"`). **≥3 karakterlik** alternatif alt-dizi olarak aranır (kök
eşleşir: `"gas"` ⊂ "aardgas"); **≤2 karakterlik** alternatif (`"au"`, `"le"`, `"m"`, `"5"`) yalnız **tam kelime**
eşleşir (`exams.js → bevatSleutel`, 2026-09-13). Soru metninde geçen kelimeyi/ismi anahtar yapma.

## theorie HTML — mevcut CSS sınıflarını kullan (yeni sınıf uydurma)
`<h3>/<h4>`, `formule-box` (tanım/anahtar kavram kutusu), `voorbeeld`/`vb-kop`/`stap` (çözümlü örnek),
`info-box` (+ `let-op` / `tip` varyantları), `table class="nask"`, `figure class="bron"`.
Görseller tercihen **inline SVG**.

## localStorage anahtarları — **okul yılı = birinci sınıf boyut** (KARIŞTIRMA)
Puanlama/istatistik **eğitim yılına göre** bölümlenir. Anahtar biçimi:
- Oefen-ilerleme: `duru_<jaarcode>_<slug>_v1` → `{ xp, streak, badges{}, beste{id:pct}, gedaan{}, pogingen{id:count}, titels{id:titel} }`
- Sınav skorları: `duru_<jaarcode>_<slug>_examens_v1` → `{ history:[ { examId, ... } ] }`
- İkisi ayrı; sınav motoru oefen-XP'ye **dokunmaz**. `_v1` / `_examens_v1` son ekleri **yapısal işaret**
  (sync + `restoreScores` + `leesVakData` bunlara göre ayırır) — **asla değiştirme**.

**`<jaarcode>` = okul yılının iki yılının son iki hanesi:** `2025-2026 → 2526`, `2026-2027 → 2627`.
Örn. HAVO 3 (2026-2027) ekonomi → `duru_2627_economi_v1` / `duru_2627_economi_examens_v1`.
Yeni ders kurarken `engine.js`/`exams.js` başındaki `SLEUTEL`/`EX_SLEUTEL`'i bu biçimde ayarla.

**Aynı ders, farklı yıl, ayrı istatistik:** Ders adı yıllar boyu aynı kalabilir ama her yıl farklı
konu/içerik → **ayrı anahtar → ayrı XP/rozet/cijfer-ortalaması**. Yeni yıl **sıfırdan** başlar;
geçen yıl arşivde salt-okunur olarak durur (skorları çalışmaya devam eder).

**Legacy istisna (DOKUNMA):** 2025-2026 (MAVO 2) dersleri kurulduğunda yıl-kodu yoktu; anahtarları
**yılsız** (`duru_nask_v1`, `duru_economi_v1`, …, `begrijpend_lezen_history`). MAVO 2 donmuştur →
bu anahtarlar asla değişmez. **Göç YAPMA.** Bunun yerine dashboard sabit bir **KEY→YIL haritasıyla**
tüm yılsız legacy anahtarları `2025-2026`'ya etiketler. Yalnızca **yeni** yıllar `duru_<jaarcode>_*`
biçimini kullanır. (Bkz. `js/dashboard.js` → `VAK_REGISTER`.)

## Yeni ders (site) oluşturma — özet
`bootstrap.js` (+ `DURU.hoofdstukken`/intro düzenle), `exams.js`, `engine.js` (`SLEUTEL`/`EX_SLEUTEL`
= yeni slug), `css/style.css`, `index.html` (başlık + sıralı `<script>` listesi) kopyala →
`js/data/*.js` yaz → her birini `index.html`'e doğru grupta ekle (exams grubu önce, engine.js en son).

## Ekledikten sonra doğrulama (zorunlu)
`node` ile `DURU.register`/`registerExamen` stub'layıp data dosyalarını `eval` ederek söz dizimi +
alan kontrolü yap (bkz. `docs/PIPELINE.md`). `index.html`'de `?v=` cache sürümünü gerektiğinde bump'la.
