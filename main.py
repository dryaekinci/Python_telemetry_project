# -*- coding: utf-8 -*-
"""
Created on Wed Nov 26 23:28:43 2025

@author: dryae
"""

from telemetry_reader import veriyi_oku
from analyzer import analiz_et
from anomaly import anomali_kontrol
from plotter import grafik_olustur
from plotter import grafik_olustur_tek

print("🚀 Telemetri Analiz Sistemi Çalışıyor...")

veri = veriyi_oku("data/sample_telemetry.csv")

print("\n--- ANALİZ SONUÇLARI ---")
analiz = analiz_et(veri)
for k, v in analiz.items():
    print(k, ":", v)

print("\n--- ANOMALİ TESPİTİ ---")
anomali_kontrol(veri)

print("\n--- GRAFİK OLUŞTURULUYOR ---")
grafik_olustur(veri)

grafik_olustur_tek(veri)