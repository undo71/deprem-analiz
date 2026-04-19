import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Türkiye gerçek deprem verileri (1999-2023)
veri = {
    "yil": [1999, 2002, 2003, 2011, 2014, 2017, 2019, 2020, 2022, 2023],
    "sehir": ["Kocaeli", "Afyon", "Bingöl", "Van", "Aegean", "Bodrum", "İzmir", "İzmir", "Düzce", "Kahramanmaraş"],
    "buyukluk": [7.6, 6.5, 6.4, 7.2, 6.9, 6.6, 5.8, 6.9, 6.0, 7.8],
    "derinlik": [17, 10, 10, 20, 10, 10, 10, 16, 10, 10],
    "can_kaybi": [17480, 44, 177, 644, 4, 2, 2, 116, 0, 50000]
}

df = pd.DataFrame(veri)

print("=== Türkiye Deprem Verileri ===")
print(df)
print()
print(f"En büyük deprem: {df['buyukluk'].max()} ({df.loc[df['buyukluk'].idxmax(), 'sehir']} {df.loc[df['buyukluk'].idxmax(), 'yil']})")
print(f"En fazla can kaybı: {df['can_kaybi'].max()} ({df.loc[df['can_kaybi'].idxmax(), 'sehir']} {df.loc[df['can_kaybi'].idxmax(), 'yil']})")
print(f"Toplam can kaybı: {df['can_kaybi'].sum()}")

# Grafik
sns.set_theme(style="darkgrid")
fig, axes = plt.subplots(2, 1, figsize=(12, 10))
fig.suptitle("Türkiye Deprem Analizi (1999-2023)", fontsize=16, fontweight="bold")

# Büyüklük grafiği
axes[0].bar(df["sehir"], df["buyukluk"], color="red", alpha=0.7)
axes[0].axhline(y=7.0, color="darkred", linestyle="--", label="Büyük deprem sınırı (7.0)")
axes[0].set_title("Şehirlere Göre Deprem Büyüklüğü")
axes[0].set_ylabel("Büyüklük (Mw)")
axes[0].tick_params(axis="x", rotation=45)
axes[0].legend()

# Can kaybı grafiği
axes[1].bar(df["sehir"], df["can_kaybi"], color="darkblue", alpha=0.7)
axes[1].set_title("Şehirlere Göre Can Kaybı")
axes[1].set_ylabel("Can Kaybı")
axes[1].tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.savefig("deprem_grafik.png", dpi=150)
plt.show()
print("Grafik kaydedildi!")


import folium

# Risk haritası
koordinatlar = {
    "Kocaeli": (40.77, 29.94),
    "Afyon": (38.75, 30.54),
    "Bingöl": (38.88, 40.50),
    "Van": (38.50, 43.38),
    "Aegean": (38.00, 27.00),
    "Bodrum": (37.03, 27.43),
    "İzmir": (38.42, 27.14),
    "Düzce": (40.84, 31.16),
    "Kahramanmaraş": (37.58, 36.94)
}

harita = folium.Map(location=[39.0, 35.0], zoom_start=6)

for _, satir in df.iterrows():
    sehir = satir["sehir"]
    if sehir in koordinatlar:
        lat, lon = koordinatlar[sehir]
        
        # Büyüklüğe göre renk
        if satir["buyukluk"] >= 7.5:
            renk = "red"
        elif satir["buyukluk"] >= 7.0:
            renk = "orange"
        else:
            renk = "blue"
        
        folium.CircleMarker(
            location=[lat, lon],
            radius=satir["buyukluk"] * 3,
            color=renk,
            fill=True,
            fill_opacity=0.7,
            popup=f"{sehir} {satir['yil']}\nBüyüklük: {satir['buyukluk']}\nCan Kaybı: {satir['can_kaybi']}"
        ).add_to(harita)

harita.save("deprem_haritasi.html")
print("Risk haritası kaydedildi: deprem_haritasi.html")