# -*- coding: utf-8 -*-
"""
Created on Wed Nov 26 23:26:36 2025

@author: dryae
"""

def analiz_et(df):
    return {
        "ortalama_hiz": df["speed"].mean(),
        "max_hiz": df["speed"].max(),
        "ortalama_sicaklik": df["temperature"].mean(),
        "max_sicaklik": df["temperature"].max(),
        "min_sicaklik": df["temperature"].min(),
        "ortalama_irtifa": df["altitude"].mean()
    }