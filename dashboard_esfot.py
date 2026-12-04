#                                                           ANÁLISIS DE DATOS (TDSD353)
#                                                 BALANCED SCORE CARD / DASHBOARD ANALÍTICO
# Nombre: Melva P. Suárez C.
# ------------------------------------------------------------------------------------------------------------------------------------------------

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import seaborn as sns


print(f'{'-'*50} librerías, colores y carga de datos {'-'*50}')

dias = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
meses_es = {1: 'Ene', 2: 'Feb', 3: 'Mar', 4: 'Abr', 5: 'May', 6: 'Jun',
            7: 'Jul', 8: 'Ago', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dic'}
c_lateral = "#5863ff"
c_activo = "#59b9e0"
c_fondo = '#f1f5f9'
c_texto = '#e0e1dd'
c_kpi = ["#32b0a2", "#a2fb2d", "#ecce38", "#e751ae"]

def cargar_datos(ruta):
    df_csv = pd.read_csv(ruta, parse_dates=['Fecha'])
    df_csv['Mes'] = df_csv['Fecha'].dt.month
    df_csv['DiaSemana'] = df_csv['Fecha'].dt.dayofweek
    resumen_men = (df_csv.groupby('Mes').agg(
        Usuarios_Activos=('Usuarios_Activos', 'mean'),
        Nuevos_Usuarios=('Nuevos_Usuarios', 'sum'),
        Tasa_Retencion=('Tasa_Retencion', 'mean'),
        Ingresos=('Ingresos', 'sum')
    ).reset_index())
    resumen_men['Etiqueta'] = resumen_men['Mes'].map(meses_es)
    return df_csv, resumen_men

