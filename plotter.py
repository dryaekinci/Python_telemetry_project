# -*- coding: utf-8 -*-
"""
Created on Wed Nov 26 23:27:55 2025

@author: dryae
"""

import matplotlib.pyplot as plt

def grafik_olustur(df):
    # 1) Hız Grafiği
    plt.figure(figsize=(8,4))
    plt.plot(df["speed"])
    plt.title("Hız (Speed)")
    plt.xlabel("Veri Noktası")
    plt.ylabel("km/h")
    plt.grid()
    plt.show()

    # 2) Sıcaklık Grafiği
    plt.figure(figsize=(8,4))
    plt.plot(df["temperature"], color="red")
    plt.title("Sıcaklık (Temperature)")
    plt.xlabel("Veri Noktası")
    plt.ylabel("°C")
    plt.grid()
    plt.show()

    # 3) İrtifa Grafiği
    plt.figure(figsize=(8,4))
    plt.plot(df["altitude"], color="green")
    plt.title("İrtifa (Altitude)")
    plt.xlabel("Veri Noktası")
    plt.ylabel("metre")
    plt.grid()
    plt.show()

def grafik_olustur_tek(df):
    fig, axs = plt.subplots(3, 1, figsize=(8,10))

    # Hız
    axs[0].plot(df["speed"])
    axs[0].set_title("Hız (Speed)")
    axs[0].set_ylabel("km/h")
    axs[0].grid()

    # Sıcaklık
    axs[1].plot(df["temperature"], color="red")
    axs[1].set_title("Sıcaklık (Temperature)")
    axs[1].set_ylabel("°C")
    axs[1].grid()

    # İrtifa
    axs[2].plot(df["altitude"], color="green")
    axs[2].set_title("İrtifa (Altitude)")
    axs[2].set_ylabel("m")
    axs[2].set_xlabel("Veri Noktası")
    axs[2].grid()

    plt.tight_layout()
    plt.show()