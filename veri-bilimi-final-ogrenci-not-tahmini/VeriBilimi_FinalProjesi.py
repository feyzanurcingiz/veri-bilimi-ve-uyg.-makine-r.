import pandas as pd
import numpy as np

np.random.seed(42)
ogrenci_sayisi = 500

haftalik_calisma = np.clip(np.round(np.random.normal(12, 4, ogrenci_sayisi), 1), 1, 25)
devamsizlik = np.clip(np.random.poisson(4, ogrenci_sayisi), 0, 20)
vize_notu = np.clip(np.round(np.random.normal(60, 15, ogrenci_sayisi)), 10, 100)

sosyo_ekonomik = np.random.choice(['Dusuk', 'Orta', 'Yuksek'], size=ogrenci_sayisi, p=[0.3, 0.5, 0.2])
ek_ders = np.random.choice(['Evet', 'Hayir'], size=ogrenci_sayisi, p=[0.35, 0.65])

ek_puan = np.where(ek_ders == 'Evet', 5, 0) + np.where(sosyo_ekonomik == 'Yuksek', 4, 0)
gurultu = np.random.normal(0, 5, ogrenci_sayisi)

final_notu = np.round(np.clip((vize_notu * 0.45) + (haftalik_calisma * 1.5) - (devamsizlik * 1.2) + ek_puan + gurultu + 15, 0, 100))

df = pd.DataFrame({
    'Haftalik_Calisma_Saati': haftalik_calisma,
    'Devamsizlik': devamsizlik,
    'Vize_Notu': vize_notu,
    'Sosyo_Ekonomik_Durum': sosyo_ekonomik,
    'Ek_Ders_Aliyor_Mu': ek_ders,
    'Final_Notu': final_notu
})

# Eksik, tekrar eden ve aykırı değerler (ileride temizlemek için)
df.loc[5:12, 'Haftalik_Calisma_Saati'] = np.nan
df.loc[20:25, 'Vize_Notu'] = np.nan
df.loc[40:43, 'Sosyo_Ekonomik_Durum'] = np.nan
df.loc[15, 'Haftalik_Calisma_Saati'] = 95.0
df.loc[30, 'Devamsizlik'] = 45
df = pd.concat([df, df.iloc[0:10]], ignore_index=True)

df.to_csv('ogrenci_not_verisi.csv', index=False)
print("Güncel veri seti başarıyla oluşturuldu!")
