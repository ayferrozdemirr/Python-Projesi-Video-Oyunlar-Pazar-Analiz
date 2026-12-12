
import pandas as pd
import numpy as np

DOSYA = "Video_Games_Sales_as_at_22_Dec_2016.csv"


def baslik(metin):
    print("\n" + "=" * 65)
    print(metin)
    print("=" * 65)


def tablo(metin, veri):
    print("\n" + metin)
    print(veri.to_string())


def normalize(degerler):
    degerler = np.asarray(degerler, dtype=float)
    fark = np.max(degerler) - np.min(degerler)

    if fark == 0:
        return np.full(len(degerler), 0.5)

    return (degerler - np.min(degerler)) / fark



baslik("A. VERİ İNCELEME VE TEMİZLEME")

df = pd.read_csv(DOSYA)

print("Satır sayısı:", df.shape[0])
print("Sütun sayısı:", df.shape[1])

tablo("Veri tipleri:", df.dtypes)
tablo("Eksik veriler:", df.isnull().sum())

print("Tekrarlanan kayıt sayısı:", df.duplicated().sum())

df = df.drop_duplicates().copy()

sayisal_sutunlar = [
    "Year_of_Release",
    "NA_Sales",
    "EU_Sales",
    "JP_Sales",
    "Other_Sales",
    "Global_Sales",
    "Critic_Score",
    "User_Score"
]

for sutun in sayisal_sutunlar:
    df[sutun] = pd.to_numeric(df[sutun], errors="coerce")

df["User_Score"] = df["User_Score"].where(
    df["User_Score"].between(0, 10)
)

df["Critic_Score"] = df["Critic_Score"].where(
    df["Critic_Score"].between(0, 100)
)

df = df.dropna(
    subset=["Name", "Platform", "Genre", "Global_Sales"]
).copy()

df = df[df["Global_Sales"] >= 0].copy()

df["Year_of_Release"] = df["Year_of_Release"].astype("Int64")

tablo("Temizleme sonrası eksik veriler:", df.isnull().sum())

print("Temizlenmiş kayıt sayısı:", len(df))

df.to_csv(
    "temizlenmis_oyunlar.csv",
    index=False,
    encoding="utf-8-sig"
)



baslik("B. PANDAS İLE SEKTÖR ANALİZİ")



en_cok_satan = df.nlargest(10, "Global_Sales")

tablo(
    "1. En çok satan 10 oyun:",
    en_cok_satan[["Name", "Platform", "Global_Sales"]]
)



sirketler = df["Publisher"].value_counts().head(5)

tablo("2. En çok oyun yayınlayan 5 şirket:", sirketler)



tur_ortalama = df.groupby("Genre")["Global_Sales"].mean()

tur_ortalama = tur_ortalama.sort_values(ascending=False)

tablo(
    "3. Oyun türlerine göre ortalama satış:",
    tur_ortalama.round(3)
)



yillara_gore = df.groupby("Year_of_Release").size()

tablo("4. Yıllara göre oyun sayısı:", yillara_gore)



bolgeler = {
    "NA_Sales": "Kuzey Amerika",
    "EU_Sales": "Avrupa",
    "JP_Sales": "Japonya",
    "Other_Sales": "Diğer bölgeler"
}

print("\n5. Bölgelere göre en popüler oyun türleri:")

for sutun, bolge in bolgeler.items():

    sonuc = df.groupby("Genre")[sutun].sum(min_count=1)

    if sonuc.notna().any():
        print(
            bolge, ":",
            sonuc.idxmax(),
            "-", round(sonuc.max(), 2),
            "milyon"
        )



platformlar = df.groupby("Platform")["Global_Sales"].sum()

platformlar = platformlar.sort_values(ascending=False)

tablo(
    "6. Platformlara göre toplam satış:",
    platformlar.round(2)
)



en_iyi_oyunlar = df.dropna(subset=["User_Score"])

en_iyi_oyunlar = en_iyi_oyunlar.sort_values(
    ["User_Score", "Global_Sales"],
    ascending=False
).head(10)

tablo(
    "7. Kullanıcı puanı en yüksek 10 oyun:",
    en_iyi_oyunlar[["Name", "Platform", "User_Score"]]
)



az_satan = df[
    (df["Critic_Score"] >= 80) &
    (df["Global_Sales"] < 0.1)
]

tablo(
    "8. Puanı yüksek ama az satan oyunlar:",
    az_satan[["Name", "Critic_Score", "Global_Sales"]]
)



baslik("C. NUMPY İLE İSTATİSTİKSEL ANALİZ")

satislar = df["Global_Sales"].to_numpy()

ortalama = np.mean(satislar)
medyan = np.median(satislar)
standart_sapma = np.std(satislar)
yuzdelik_90 = np.percentile(satislar, 90)

print("Ortalama satış:", round(ortalama, 3), "milyon")
print("Medyan:", round(medyan, 3))
print("Standart sapma:", round(standart_sapma, 3))
print("90. yüzdelik dilim:", round(yuzdelik_90, 3))



ortalama_ustu = np.mean(satislar > ortalama) * 100

print(
    "Ortalama üzerinde satış yapan oyunların yüzdesi:",
    round(ortalama_ustu, 2)
)



puanli_oyunlar = df[
    ["Critic_Score", "Global_Sales"]
].dropna()

puanlar = puanli_oyunlar["Critic_Score"].to_numpy()
puanli_satislar = puanli_oyunlar["Global_Sales"].to_numpy()

korelasyon = np.nan

if len(puanlar) > 1:
    if np.std(puanlar) > 0 and np.std(puanli_satislar) > 0:
        korelasyon = np.corrcoef(puanlar, puanli_satislar)[0, 1]

print("Puan ve satış korelasyonu:", round(korelasyon, 4))



df["Satis_Kategorisi"] = np.where(
    satislar < 0.1, "Başarısız",
    np.where(
        satislar < 1, "Normal",
        np.where(
            satislar < 5, "Başarılı", "Rekor"
        )
    )
)

tablo(
    "Satış kategorilerine göre oyun sayısı:",
    df["Satis_Kategorisi"].value_counts()
)

df.to_csv(
    "temizlenmis_oyunlar.csv",
    index=False,
    encoding="utf-8-sig"
)



baslik("D. OYUN YATIRIM KARAR SİSTEMİ")

df["Basarili"] = (df["Global_Sales"] >= 1).astype(int)

yatirim = df.groupby("Genre").agg(

    Ortalama_Satis=("Global_Sales", "mean"),

    Ortalama_Puan=("Critic_Score", "mean"),

    Basari_Yuzdesi=("Basarili", "mean"),

    Standart_Sapma=(
        "Global_Sales",
        lambda x: np.std(x.to_numpy())
    ),

    Oyun_Sayisi=("Name", "size")
)

yatirim["Basari_Yuzdesi"] *= 100



satis_puani = normalize(yatirim["Ortalama_Satis"])

basari_puani = normalize(yatirim["Basari_Yuzdesi"])

risk_puani = 1 - normalize(yatirim["Standart_Sapma"])

oyun_sayisi_puani = normalize(yatirim["Oyun_Sayisi"])

puanlar = yatirim["Ortalama_Puan"].to_numpy()

elestirmen_puani = np.full(len(puanlar), 0.5)

gecerli = np.isfinite(puanlar)

if gecerli.any():
    elestirmen_puani[gecerli] = normalize(puanlar[gecerli])




yatirim["Potansiyel"] = (

    satis_puani * 0.30 +

    elestirmen_puani * 0.20 +

    basari_puani * 0.30 +

    risk_puani * 0.10 +

    oyun_sayisi_puani * 0.10

) * 100

yatirim = yatirim.sort_values(
    "Potansiyel",
    ascending=False
)

tablo(
    "Oyun türlerinin yatırım potansiyeli:",
    yatirim.round(2)
)

yatirim.to_csv(
    "yatirim_analizi.csv",
    encoding="utf-8-sig"
)



ilk_uc = yatirim.head(3)

tablo(
    "Yatırım potansiyeli en yüksek 3 oyun türü:",
    ilk_uc[["Potansiyel"]].round(2)
)



baslik("OYUN SEKTÖRÜ ANALİZ RAPORU")

bolge_satislari = df[list(bolgeler)].sum(min_count=1).dropna()

if bolge_satislari.empty:
    en_guclu_bolge = "Bilinmiyor"
else:
    en_guclu_bolge = bolgeler[bolge_satislari.idxmax()]

rapor = [

    "En popüler platform: " + str(platformlar.index[0]),

    "En başarılı oyun türü: " + str(tur_ortalama.index[0]),

    "En güçlü bölgesel pazar: " + en_guclu_bolge,

    "Ortalama oyun satışı: " + str(round(ortalama, 3)) + " milyon",

    "Puan ve satış korelasyonu: " + str(round(korelasyon, 4)),

    "\nYATIRIM ÖNERİLERİ"
]

for sira, (tur, veri) in enumerate(ilk_uc.iterrows(), 1):

    rapor.append(
        f"{sira}. {tur} - Potansiyel: {veri['Potansiyel']:.2f}/100"
    )

rapor.append(
    "\nNot: Bu analiz 2016 dönemine ait tarihsel verilerle yapılmıştır."
)

sonuc = "\n".join(rapor)

print(sonuc)

with open("analiz_raporu.txt", "w", encoding="utf-8") as dosya:
    dosya.write("OYUN SEKTÖRÜ ANALİZ RAPORU\n\n")
    dosya.write(sonuc)

print("\nAnaliz başarıyla tamamlandı.")
print("Sonuç dosyaları oluşturuldu.")
