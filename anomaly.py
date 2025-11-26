# -*- coding: utf-8 -*-
"""
Created on Wed Nov 26 23:27:06 2025

@author: dryae
"""

def anomali_kontrol(df):
    for i, row in df.iterrows():
        if row["temperature"] > 70:
            print(f"⚠️  Sıcaklık Anomali! Index={i}, Değer={row['temperature']}")
        if row["speed"] > 250:
            print(f"⚠️  Hız Anomali! Index={i}, Değer={row['speed']}")
