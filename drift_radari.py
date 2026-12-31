"""Drift Radarı — ürün çekirdeği.

Modelin eğitildiği metinler (eski) ile izlenen yeni metinleri karşılaştırır;
kelime drift'ini, aynı büyüklükte gürültü tabanını, yükselen/düşen kelimeleri
ve etiket gerektirmeyen tahmin dağılımı kaymasını hesaplar, bir öneri üretir.
"""
import numpy as np
import pandas as pd
from scipy.spatial.distance import jensenshannon
from sklearn.feature_extraction.text import CountVectorizer

ESIK_ORTA, ESIK_YUKSEK = 1.5, 2.0          # oran = drift / gürültü tabanı
ONERILER = {
    "DÜŞÜK":  "Yeniden eğitime gerek yok.",
    "ORTA":   "Yakından izleyin; etiketli örneklerle başarıyı kontrol edin.",
    "YÜKSEK": "Modeli güncel veriyle yeniden eğitin.",
}


def log_odds_z(y_i, y_j, onsel):
    """Monroe vd. (2008): Dirichlet öncüllü log-odds oranının z-skoru."""
    a0, n_i, n_j = onsel.sum(), y_i.sum(), y_j.sum()
    delta = (np.log((y_i + onsel) / (n_i + a0 - y_i - onsel))
             - np.log((y_j + onsel) / (n_j + a0 - y_j - onsel)))
    return delta / np.sqrt(1 / (y_i + onsel) + 1 / (y_j + onsel))


def seviye_bul(oran):
    return "YÜKSEK" if oran >= ESIK_YUKSEK else "ORTA" if oran >= ESIK_ORTA else "DÜŞÜK"


def drift_radari(eski, yeni, model, tekrar=3, seed=42, kelime_sayisi=2000):
    """eski: modelin eğitildiği metinler, yeni: izlenen metinler (str listesi/Series)."""
    eski = pd.Series(list(eski), dtype=str).reset_index(drop=True)
    yeni = pd.Series(list(yeni), dtype=str).reset_index(drop=True)
    cv = CountVectorizer(lowercase=True, strip_accents="unicode", stop_words="english",
                         token_pattern=r"(?u)\b[a-z]{3,}\b", max_features=kelime_sayisi)
    cv.fit(eski)                                       # sözlük: eski verinin en sık kelimeleri
    kelimeler = cv.get_feature_names_out()

    def sayim(metinler):
        return np.asarray(cv.transform(metinler).sum(axis=0)).ravel().astype(float)

    s_eski, s_yeni = sayim(eski), sayim(yeni)
    if s_yeni.sum() == 0:
        raise ValueError("Yeni metinlerde modelin tanıdığı hiçbir kelime yok.")

    # 1) Kelime drift'i
    js_kelime = float(jensenshannon(s_eski / s_eski.sum(), s_yeni / s_yeni.sum(), base=2))

    # 2) Boyuta duyarlı gürültü tabanı: eski veriden YENİ ile aynı büyüklükte örneklem
    rng = np.random.default_rng(seed)
    boyut = min(len(yeni), len(eski) // 2)
    gurultuler = []
    for _ in range(tekrar):
        i = rng.choice(len(eski), size=boyut, replace=False)
        maske = np.zeros(len(eski), bool); maske[i] = True
        a, b = sayim(eski[~maske]), sayim(eski[maske])
        gurultuler.append(jensenshannon(a / a.sum(), b / b.sum(), base=2))
    gurultu = float(np.mean(gurultuler))
    oran = js_kelime / gurultu

    # 3) Yükselen ve düşen kelimeler
    onsel = (s_eski + s_yeni) / (s_eski.sum() + s_yeni.sum()) * 1000
    z = pd.Series(log_odds_z(s_yeni, s_eski, onsel), index=kelimeler)
    yukselen = z.nlargest(10).rename("z").rename_axis("kelime").reset_index()
    dusen = z.nsmallest(10).rename("z").rename_axis("kelime").reset_index()

    # 4) Etiketsiz sinyal: modelin tahmin dağılımı kaydı mı?
    t_eski = pd.Series(model.predict(eski)).value_counts(normalize=True)
    t_yeni = pd.Series(model.predict(yeni)).value_counts(normalize=True)
    siniflar = sorted(set(t_eski.index) | set(t_yeni.index) | set(getattr(model, "classes_", [])))
    t_eski, t_yeni = t_eski.reindex(siniflar, fill_value=0), t_yeni.reindex(siniflar, fill_value=0)
    js_tahmin = float(jensenshannon(t_eski, t_yeni, base=2))

    seviye = seviye_bul(oran)
    return {
        "n_eski": len(eski), "n_yeni": len(yeni),
        "js_kelime": js_kelime, "gurultu": gurultu, "oran": oran, "js_tahmin": js_tahmin,
        "seviye": seviye, "oneri": ONERILER[seviye],
        "yukselen": yukselen, "dusen": dusen,
        "tahmin_dagilimi": pd.DataFrame({"kategori": siniflar, "egitim_donemi": t_eski.values, "yeni_veri": t_yeni.values}),
    }


def neden_kelimeler(model, metin, sinif=None, k=5):
    """Bir metnin tahminini en çok etkileyen kelimeler (TF-IDF değeri × sınıf ağırlığı)."""
    vek, clf = model.named_steps["tfidf"], model.named_steps["model"]
    if sinif is None:
        sinif = model.predict([metin])[0]
    x = vek.transform([metin])
    j = list(clf.classes_).index(sinif)
    katki = x.multiply(clf.coef_[j]).toarray().ravel()
    sozluk = vek.get_feature_names_out()
    en = np.argsort(katki)[::-1][:k]
    return [(sozluk[i], float(katki[i])) for i in en if katki[i] > 0]
