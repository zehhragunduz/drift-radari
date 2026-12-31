"""Drift Radarı — tanıtım sitesi (müşteriyi karşılayan ana sayfa).
Sayfadaki bütün sayılar projenin sonuç tablolarından okunur."""
from pathlib import Path

import pandas as pd
import streamlit as st

from site_stil import SITE_CSS
from stil import tek_satir, tr

TAB = Path(__file__).resolve().parent.parent / "outputs" / "tables"


@st.cache_data(show_spinner=False)
def oku(ad):
    return pd.read_csv(TAB / f"{ad}.csv")


# ------------------------------------------------------------------ sayılar (sonuç tablolarından)
f1 = oku("model_yillara_gore_f1").query("model == 'LR'").set_index("yil")["macro_f1"]
egitim_f1, f1_2020 = f1["egitim_ici_valid"], f1["2020"]
kayip = (egitim_f1 - f1_2020) * 100
kz = oku("model_rastgele_vs_zamansal").query("model == 'LR'").set_index("bolme")["macro_f1"]
rastgele, zamansal = kz["rastgele"], kz["zamansal (2016-2022)"]
ye = oku("model_yeniden_egitim")
kazanc_veri = (ye["macro_f1"].iloc[1] - ye["macro_f1"].iloc[0]) * 100
acc_once, acc_sonra = ye["accuracy"].iloc[0], ye["accuracy"].iloc[-1]
zo = oku("model_zengin_ozellik")["macro_f1"]
kazanc_model = (zo.iloc[1] - zo.iloc[0]) * 100
radar = oku("drift_radari_yillik")
SEV = {"DÜŞÜK": "#3DDC84", "ORTA": "#FF9F43", "YÜKSEK": "#FF5D5D"}
r2020 = radar.set_index("yil").loc[2020]

st.markdown(SITE_CSS, unsafe_allow_html=True)


def blok(s):
    st.markdown(tek_satir(s), unsafe_allow_html=True)


# ------------------------------------------------------------------ menü ve giriş
blok(f"""
<div class="site">
<nav class="nav">
  <div class="logo"><span class="logo-radar"></span>Drift Radarı</div>
  <div class="menu"><a href="#sorun">Sorun</a><a href="#nasil">Nasıl çalışır</a><a href="#kanit">Kanıtlar</a><a href="#pilot">Pilot</a></div>
  <a class="btn btn-ana btn-kucuk" href="demo" target="_self">Canlı demo →</a>
</nav>

<section class="hero">
  <div>
    <div class="ust-etiket"><i></i>Metin sınıflandırma modelleri için erken uyarı sistemi</div>
    <h1>Modeliniz eskiyor.<br><span class="parlak">Siz fark etmeden.</span></h1>
    <p class="hero-metin">Haberleri, yorumları ya da destek taleplerini otomatik sınıflandıran modeller zamanla sessizce kötüleşir. Drift Radarı bunu <b style="color:#E6EDF5">etiketli veri istemeden</b> fark eder ve modelinizi ne zaman yeniden eğitmeniz gerektiğini söyler.</p>
    <div class="hero-btn">
      <a class="btn btn-ana" href="demo" target="_self">Canlı demoyu deneyin →</a>
      <a class="btn btn-ikinci" href="#nasil">Nasıl çalışır?</a>
    </div>
  </div>
  <div class="sahne">
    <div class="buyuk-radar"><div class="h"></div><div class="v"></div>
      <div class="hedef" style="left:68%;top:26%"></div><div class="kelime-hedef" style="left:71%;top:20%">covid</div>
      <div class="hedef" style="left:24%;top:62%;animation-delay:.7s"></div><div class="kelime-hedef" style="left:12%;top:68%;animation-delay:.7s">brexit</div>
      <div class="hedef mavi" style="left:55%;top:78%;animation-delay:1.3s"></div><div class="kelime-hedef" style="left:58%;top:83%;animation-delay:1.3s">metoo</div>
    </div>
    <div class="yuzen" style="top:30px;right:-6px"><span style="color:#FF9F43">● </span><b>ORTA · {tr(r2020['oran'], 2)}×</b><small>2020 haberleri · öneri: yakından izleyin</small></div>
    <div class="yuzen alt" style="bottom:36px;left:-10px"><span style="color:#3DDC84">● </span><b>DÜŞÜK · 0,71×</b><small>kontrol verisi · alarm yok</small></div>
  </div>
</section>

<div class="serit">
  <div><b>209.481</b><span>haber analiz edildi</span></div>
  <div><b>2012–2022</b><span>11 yıllık arşiv</span></div>
  <div><b>0 etiket</b><span>izleme için gerekmez</span></div>
  <div><b>Saniyeler</b><span>içinde tarama sonucu</span></div>
</div>
</div>
""")

# ------------------------------------------------------------------ sorun
blok(f"""
<div class="site">
<section class="bolum" id="sorun">
  <div class="goster">
    <div class="bolum-etiket">Sorun</div>
    <h2>Modeliniz hata vermez. Sadece yanılmaya başlar.</h2>
    <p class="bolum-metin">Kodunuz aynı, modeliniz aynı. Değişen tek şey dünya. 2014–2015 haberleriyle eğitilen bir sınıflandırıcıyı yıllar içinde izledik:</p>
  </div>
  <div class="problem goster">
    <div class="kutu"><div class="sayac ondalik sayi-dev" style="--hedef:{round(egitim_f1 * 100)};color:#4FB3E8"></div><p class="altyazi">Eğitildiği dönemde başarı (macro-F1)</p></div>
    <div class="ok">→</div>
    <div class="kutu"><div class="sayac ondalik sayi-dev" style="--hedef:{round(f1_2020 * 100)};color:#FF9F43"></div><p class="altyazi">Aynı model, 2020 haberlerinde</p></div>
    <div class="ok">=</div>
    <div class="kutu" style="border-color:rgba(255,93,93,.45)"><div class="sayac eksi sayi-dev" style="--hedef:{round(kayip)};color:#FF5D5D"></div><p class="altyazi">puan sessiz başarı kaybı</p></div>
  </div>
</section>

<section class="bolum" id="neden">
  <div class="goster">
    <div class="bolum-etiket">Neden oluyor?</div>
    <h2>Dünya değişiyor, kelimeler de değişiyor.</h2>
    <p class="bolum-metin">Aşağıdaki kelimeleri hiçbir insan seçmedi: Drift Radarı her dönemin öne çıkan kelimelerini kendisi buldu. 2014–2015 verisiyle eğitilmiş bir model bunların hiçbirini görmedi.</p>
  </div>
  <div class="serit-dis goster"><div class="serit-ic">
    {''.join(2 * ['<div class="olay"><b>2015</b><code>hebdo</code><code>deflategate</code></div><div class="olay"><b>2016</b><code>brexit</code><code>zika</code><code>aleppo</code></div><div class="olay"><b>2017</b><code>metoo</code><code>trumpcare</code></div><div class="olay"><b>2018</b><code>analytica</code><code>kavanaugh</code></div><div class="olay"><b>2019–2022</b><code>covid</code><code>fauci</code><code>tiktok</code></div>'])}
  </div></div>
</section>
</div>
""")

# ------------------------------------------------------------------ nasıl çalışır
blok("""
<div class="site">
<section class="bolum" id="nasil">
  <div class="goster">
    <div class="bolum-etiket">Nasıl çalışır?</div>
    <h2>Dört sinyal. Tek net öneri.</h2>
    <p class="bolum-metin">Modelinizin eğitildiği metinlerle yeni gelen metinleri karşılaştırırız. Yeni metinlerin doğru etiketini bilmenize gerek yoktur.</p>
  </div>
  <div class="izgara-4 goster">
    <div class="kutu"><div class="adim-no">01</div><h3>Kelime drift’i</h3><p>Yeni metinlerin kelime dağılımı, eğitim verisinden ne kadar uzaklaştı? Jensen–Shannon uzaklığıyla ölçülür.</p></div>
    <div class="kutu"><div class="adim-no">02</div><h3>Gürültü tabanı</h3><p>Aynı büyüklükte rastgele örneklemlerle karşılaştırılır: fark rastlantının kaç katı? Boşuna alarm yok.</p></div>
    <div class="kutu"><div class="adim-no">03</div><h3>Yükselen kelimeler</h3><p>Değişimi hangi kelimeler yapıyor? İstatistiksel güveniyle birlikte (log-odds z-skoru).</p></div>
    <div class="kutu"><div class="adim-no">04</div><h3>Tahmin kayması</h3><p>Modeliniz eskisine göre farklı kategoriler mi tahmin ediyor? Etiket gerektirmeyen ikinci sinyal.</p></div>
  </div>
  <div class="sonuc-bant goster">
    <h3>→ Tek öneri</h3>
    <div class="seviyeler">
      <span class="seviye" style="--r:#3DDC84">● DÜŞÜK · gerek yok</span>
      <span class="seviye" style="--r:#FF9F43">● ORTA · yakından izleyin</span>
      <span class="seviye" style="--r:#FF5D5D">● YÜKSEK · yeniden eğitin</span>
    </div>
  </div>
</section>
</div>
""")

# ------------------------------------------------------------------ kanıtlar
yil_kutulari = "".join(f'<div class="yil" style="--r:{SEV[r.seviye]}"><b>{r.yil}</b><span>{tr(r.oran, 2)}×</span></div>' for r in radar.itertuples())
blok(f"""
<div class="site">
<section class="bolum" id="kanit">
  <div class="goster">
    <div class="bolum-etiket">Kanıtlar</div>
    <h2>Vaat değil, ölçüm.</h2>
    <p class="bolum-metin">Aşağıdaki her sayı, 209.481 haberlik arşiv üzerinde yaptığımız testlerin sonucudur.</p>
  </div>
  <div class="izgara-3 goster">
    <div class="kutu">
      <div class="kutu-ikon">🎯</div><h3>Rakipleriniz size %{round(rastgele * 100)} der.</h3>
      <p>Çoğu ekip modelini veriyi rastgele bölerek test eder. Bu, gelecekten bilgi sızdırır.</p>
      <div class="kiyas">
        <div class="kiyas-satir"><span>Rastgele test</span><div class="kiyas-iz"><div class="kiyas-dolu" style="--w:{rastgele * 100:.0f}%;--c:#8FA6BD"></div></div><b>%{round(rastgele * 100)}</b></div>
        <div class="kiyas-satir"><span>Gerçek hayat</span><div class="kiyas-iz"><div class="kiyas-dolu" style="--w:{zamansal * 100:.0f}%;--c:linear-gradient(90deg,#B8641F,#FF9F43)"></div></div><b>%{round(zamansal * 100)}</b></div>
      </div>
      <p class="vurgu">Aradaki {tr((rastgele - zamansal) * 100, 1)} puanı biz gizlemiyoruz.</p>
    </div>
    <div class="kutu">
      <div class="kutu-ikon">📡</div><h3>Radar boşuna ötmez.</h3>
      <p>Eğitim verisinin kendisinde <b style="color:#3DDC84">0,71× DÜŞÜK</b>. Sonraki her yılda alarm verdi:</p>
      <div class="yillar">{yil_kutulari}</div>
      <p class="vurgu yesil">Alarm verdiği her yılda başarı gerçekten düştü.</p>
    </div>
    <div class="kutu">
      <div class="kutu-ikon">💡</div><h3>Pahalı model değil, doğru zaman.</h3>
      <p>2019–2022 haberlerinde başarıyı artırmanın iki yolunu karşılaştırdık:</p>
      <div class="kiyas">
        <div class="kiyas-satir"><span>Karmaşık model</span><div class="kiyas-iz"><div class="kiyas-dolu" style="--w:{max(kazanc_model / kazanc_veri * 100, 4):.0f}%;--c:#8FA6BD"></div></div><b>+{tr(kazanc_model, 1)}</b></div>
        <div class="kiyas-satir"><span>Güncel veri</span><div class="kiyas-iz"><div class="kiyas-dolu" style="--w:100%;--c:linear-gradient(90deg,#2A8BC4,#38E1C6)"></div></div><b>+{tr(kazanc_veri, 1)}</b></div>
      </div>
      <p class="vurgu yesil">Aynı miktarda güncel veri {kazanc_veri / kazanc_model:.0f} kat fazla kazandırdı. Accuracy {tr(acc_once, 2)} → {tr(acc_sonra, 2)}.</p>
    </div>
  </div>
</section>

<section class="bolum">
  <div class="goster">
    <div class="bolum-etiket">Neden Drift Radarı?</div>
    <h2>Güvenebileceğiniz bir ürün.</h2>
  </div>
  <div class="izgara-4 goster">
    <div class="kutu"><div class="kutu-ikon">🏷️</div><h3>Etiket gerektirmez</h3><p>Yeni metinleri kimsenin etiketlemesine gerek yok. Etiketleme maliyeti sıfır.</p></div>
    <div class="kutu"><div class="kutu-ikon">🔍</div><h3>Açıklanabilir</h3><p>Her alarmın arkasındaki kelimeleri ve her tahmini yapan kelimeleri gösterir.</p></div>
    <div class="kutu"><div class="kutu-ikon">🧱</div><h3>Sağlam veri hattı</h3><p>Bronze–Silver–Gold katmanları, SHA-256 doğrulama, SQL veri ambarı.</p></div>
    <div class="kutu"><div class="kutu-ikon">🔒</div><h3>Gizlilik</h3><p>Kişisel veriler (yazar adları) gizli tuzla maskelenir, dışarı çıkmaz.</p></div>
  </div>
</section>
</div>
""")

# ------------------------------------------------------------------ şeffaflık ve pilot
blok(f"""
<div class="site">
<section class="bolum">
  <div class="izgara-2 goster" style="margin-top:0;align-items:center">
    <div>
      <div class="bolum-etiket">Şeffaflık</div>
      <h2>Neyi henüz bilmediğimizi de söylüyoruz.</h2>
      <p class="bolum-metin">Bu yüzden size satın almayı değil, önce kendi verinizde bir pilotu öneriyoruz.</p>
    </div>
    <div class="kutu">
      <ul class="liste">
        <li>Ürün şimdiye kadar tek kaynakta (HuffPost, İngilizce) test edildi.</li>
        <li>Alarm eşikleri (1,5× ve 2×) bu veriye göre belirlendi; sizin verinize göre ayarlanmalı.</li>
        <li>Yıl yıl bakıldığında drift ile başarı birebir eşleşmiyor (ρ = −0,29); sınıf dağılımı da önemli.</li>
        <li>Sonraki sürüm: model güveni ek sinyal olarak (doğruda 0,70, hatada 0,53).</li>
      </ul>
    </div>
  </div>
</section>

<section class="pilot goster" id="pilot">
  <div class="bolum-etiket">Pilot</div>
  <h2>Bir modelinizle başlayalım.</h2>
  <p class="bolum-metin">Modelinizi ve eğitim verinizi bağlayın, yeni metinlerinizi tarayalım, alarm geldiğinde ne kazanacağınızı birlikte görelim.</p>
  <div class="pilot-adim"><span>① Bağlayın</span><span>② Tarayalım</span><span>③ Zamanında yeniden eğitin</span></div>
  <a class="btn btn-ana" href="demo" target="_self" style="font-size:1.1rem;padding:16px 32px">Canlı demoyu şimdi deneyin →</a>
</section>

<footer class="alt-bilgi">
  <span>📡 Drift Radarı · DDI-37 Doğal Dil İşleme projesi · Zehra Gündüz</span>
  <span>Veri: News Category Dataset v3 (R. Misra), CC BY 4.0</span>
</footer>
</div>
""")
