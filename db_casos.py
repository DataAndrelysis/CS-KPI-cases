# -*- coding: utf-8 -*-
"""
Created on Fri Jul 17 11:36:33 2026

@author: Tati
"""

import pandas as pd
import random
import numpy as np
from pandas.plotting import scatter_matrix
import matplotlib.pyplot as plt
import seaborn as sns

pd.set_option("display.max_rows", None)

df=pd.read_csv("C:\\Users\\Tati\\Documents\\Curso Python Tecmilenio\\Analisis de datos python\\casos_cc.csv", encoding="utf-8")

#DEFINICIÓN DE DATA FRAMES

df_notna = df.dropna(subset=["time", "age"])
df_notna = df.drop(columns=["case#", "location", "date"]) #estas columnas no tienen uso práctico o no tienen suficientes valores


#Definición por método de contacto
df_email = df[df["channel"] == "email" ]
df_chats = df[df["channel"] == "chats" ]
df_phones = df[df["channel"] == "phones" ]
df_live = df[df["channel"].isin(["chats", "phones"])]

#Casos "Extra care"
df_ec = df[df["time"].isna() | (df["EXTRA CARE"] == "yes")]

dfec_email = df_ec[df_ec["channel"] == "email" ]
dfec_chats = df_ec[df_ec["channel"] == "chats" ]
dfec_phones = df_ec[df_ec["channel"] == "phones" ]
dfec_live = df_ec[df_ec["channel"].isin(["chats", "phones"])]

#Casos exluyendo "Extra care"
df_noec = df.dropna(subset=["time"])

#VISUALIZACIÓN

#Comparación de media y promedio de tiempos por canales:
    
mean = df_email["time"].mean()
median = df_email["time"].median()

counts, bins, patches = plt.hist(df_email["time"], bins=20, color='green')

# annotate each bar
for count, patch in zip(counts, patches):
    if count > 0:  # avoid cluttering with zeros
        x = patch.get_x() + patch.get_width() / 2
        y = patch.get_height()
        plt.text(x, y, int(count), ha='center', va='bottom')

plt.axvline(mean, color='red', linestyle='--', label=f"Promedio: {mean:.2f}")
plt.axvline(median, color='orange', linestyle='-', label=f"Media: {median:.2f}")
plt.text(x, y + 0.5, int(count), ha='center', va='bottom', fontsize=8)
plt.legend()

plt.xlabel("Tiempo")
plt.title("Histograma de tiempo en correos")

plt.show()

mean = df_chats["time"].mean()
median = df_chats["time"].median()

counts, bins, patches = plt.hist(df_chats["time"], bins=20, color='green')

# annotate each bar
for count, patch in zip(counts, patches):
    if count > 0:  # avoid cluttering with zeros
        x = patch.get_x() + patch.get_width() / 2
        y = patch.get_height()
        plt.text(x, y, int(count), ha='center', va='bottom')

plt.axvline(mean, color='red', linestyle='--', label=f"Promedio: {mean:.2f}")
plt.axvline(median, color='orange', linestyle='-', label=f"Media: {median:.2f}")
plt.text(x, y + 0.5, int(count), ha='center', va='bottom', fontsize=8)
plt.legend()

plt.xlabel("Tiempo")
plt.title("Histograma de tiempo en chats")

plt.show()

mean = df_phones["time"].mean()
median = df_phones["time"].median()

counts, bins, patches = plt.hist(df_phones["time"], bins=20, color='green')

# annotate each bar
for count, patch in zip(counts, patches):
    if count > 0:  # avoid cluttering with zeros
        x = patch.get_x() + patch.get_width() / 2
        y = patch.get_height()
        plt.text(x, y, int(count), ha='center', va='bottom')

plt.axvline(mean, color='red', linestyle='--', label=f"Promedio: {mean:.2f}")
plt.axvline(median, color='orange', linestyle='-', label=f"Media: {median:.2f}")
plt.text(x, y + 0.5, int(count), ha='center', va='bottom', fontsize=8)
plt.legend()

plt.xlabel("Tiempo")
plt.title("Histograma de tiempo en llamadas")

plt.show()

mean = df_live["time"].mean()
median = df_live["time"].median()

counts, bins, patches = plt.hist(df_live["time"], bins=20, color='green')

# annotate each bar
for count, patch in zip(counts, patches):
    if count > 0:  # avoid cluttering with zeros
        x = patch.get_x() + patch.get_width() / 2
        y = patch.get_height()
        plt.text(x, y, int(count), ha='center', va='bottom')

plt.axvline(mean, color='red', linestyle='--', label=f"Promedio: {mean:.2f}")
plt.axvline(median, color='orange', linestyle='-', label=f"Media: {median:.2f}")
plt.text(x, y + 0.5, int(count), ha='center', va='bottom', fontsize=8)
plt.legend()

plt.xlabel("Tiempo")
plt.title("Histograma de tiempo en llamadas y chats")

plt.show()

#Ahora dividido por meses

def plot_hist(df, channel_name, month):
    data = df[
        (df["channel"] == channel_name) &
        (df["date"].dt.month == month)
    ]["time"]

    mean = data.mean()
    median = data.median()

    plt.figure()

    counts, bins, patches = plt.hist(data, bins=20, color='green')  
    # annotate bars
    for count, patch in zip(counts, patches):
        if count > 0:
            x = patch.get_x() + patch.get_width() / 2
            y = patch.get_height()
            plt.text(x, y, int(count), ha='center', va='bottom', fontsize=8)

    # lines
    plt.axvline(mean, color='red', linestyle='--', label=f"Promedio: {mean:.2f}")
    plt.axvline(median, color='orange', linestyle='-', label=f"Media: {median:.2f}")

    plt.xlabel("Tiempo")
    plt.ylabel("Frecuencia")
    plt.title(f"{channel_name.capitalize()} - Mes {month}")
    plt.legend()

    plt.show()
    

###################################################################################################################

df["contact reason"].value_counts()
