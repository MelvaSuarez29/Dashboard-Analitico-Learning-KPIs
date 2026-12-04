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


print(f"{'-'*50} librerías, colores y carga de datos {'-'*50}")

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

def calcular_kpis(df_f):
    return [('USUARIOS ACTIVOS (último día)', f"{int(df_f['Usuarios_Activos'].iloc[-1]):,}"),
            ('NUEVOS USUARIOS (total)', f"{int(df_f['Nuevos_Usuarios'].sum()):,}"),
            ('RETENCIÓN PROMEDIO', f"{df_f['Tasa_Retencion'].mean():.1%}"),
            ('INGRESOS ACUMULADOS', f"$ {df_f['Ingresos'].sum():,.0f}")
            ]

def generar_analisis(df_f, res_f):
    if len(res_f) < 3:
        return 'Selecciona al menos 3 meses para generar el análisis.'
    texto = []
    i = res_f['Ingresos'].idxmax()

    texto.append(f"1) MES CON MAYORES INGRESOS\n   {res_f.loc[i, 'Etiqueta']}: ${res_f.loc[i, 'Ingresos']:,.0f} "
                f"({res_f.loc[i, 'Ingresos'] / res_f['Ingresos'].mean() - 1:+.1%} sobre el promedio mensual)."
                )
    
    crec = res_f['Usuarios_Activos'].pct_change()
    j = crec.idxmax()
    k = res_f['Nuevos_Usuarios'].idxmax()

    texto.append(f"\n2) MES CON MAYOR CRECIMIENTO DE USUARIOS\n   Usuarios activos: {res_f.loc[j, 'Etiqueta']} "
                f"({crec[j]:+.1%} frente al mes anterior).\n   Más nuevos usuarios: "
                f"{res_f.loc[k, 'Etiqueta']} ({int(res_f.loc[k, 'Nuevos_Usuarios']):,} altas).")
    r = df_f['Usuarios_Activos'].corr(df_f['Ingresos'])

    fuerza = ('muy fuerte' if abs(r) >= 0.8 else 'fuerte' if abs(r) >= 0.6
            else 'moderada' if abs(r) >= 0.4 else 'débil')
    
    texto.append(f"\n3) RELACIÓN USUARIOS ACTIVOS - INGRESOS\n   r = {r:.3f} (relación {fuerza} y "
                 f"{'positiva' if r > 0 else 'negativa'}; R² = {r * r:.1%}). Correlación no implica causalidad.")
    
    pend = np.polyfit(np.arange(len(res_f)), res_f['Tasa_Retencion'], 1)[0]

    tendencia = 'MEJORÓ' if pend > 0.0005 else 'EMPEORÓ' if pend < -0.0005 else 'se mantuvo ESTABLE'

    texto.append(f"\n4) EVOLUCIÓN DE LA RETENCIÓN\n   La retención {tendencia} "
                 f"(tendencia de {pend * 100:+.2f} puntos porcentuales por mes).")
    
    ing_dia = df_f.groupby('DiaSemana')['Ingresos'].mean()
    texto.append(f"\nHALLAZGO ADICIONAL (patrón semanal)\n   Mejor día: {dias[ing_dia.idxmax()]} "
                f"(${ing_dia.max():,.0f} promedio); peor día: {dias[ing_dia.idxmin()]} (${ing_dia.min():,.0f}).")
    
    texto.append('\n5) RECOMENDACIONES A LA GERENCIA')

    if pend < -0.0005:
        texto.append('- Reforzar la retención: seguimiento a usuarios inactivos y rutas de aprendizaje.')
    else:
        texto.append('- La retención es estable: probar mejoras (gamificación, tutorías) para subirla.')
    if res_f['Nuevos_Usuarios'].iloc[-3:].mean() < res_f['Nuevos_Usuarios'].iloc[:3].mean():
        texto.append(' - La captación cae: invertir en marketing y alianzas académicas.')
    else:
        texto.append('- Mantener las campañas de captación que funcionaron.')
    if r >= 0.6:
        texto.append('- Los ingresos dependen de los usuarios activos: priorizar activación y reactivación.')
    texto.append(f"- Lanzar promociones o contenido nuevo en {dias[ing_dia.idxmin()]}, el día más débil.")
    return '\n'.join(texto)

def g_barras(ax, df_f, res_f):
    ax.bar(range(len(res_f)), res_f['Ingresos'], color='#2a6f97')
    ax.set_title('Ingresos por mes (barras)', fontsize=10, fontweight='bold')
    ax.set_xticks(range(len(res_f)))
    ax.set_xticklabels(res_f['Etiqueta'], rotation=45, fontsize=8)

def g_lineas(ax, df_f, res_f):
    ax.plot(df_f['Fecha'], df_f['Usuarios_Activos'].rolling(7).mean(), 
            color="#247c31", label='Activos (media 7d)')
    
    eje2 = ax.twinx()
    eje2.plot(df_f['Fecha'], df_f['Nuevos_Usuarios'].rolling(7).mean(), 
            color="#ef8543", label='Nuevos (media 7d)')
    eje2.grid(False)

    ax.set_title('Usuarios activos y nuevos (líneas)', fontsize=10, fontweight='bold')
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = eje2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=8, loc='upper left')
    ax.tick_params(axis='x', rotation=30, labelsize=8)

def g_hist(ax, df_f, res_f):
    ax.hist(df_f['Tasa_Retencion'], bins=12, color='#8338ec', edgecolor='white')
    ax.axvline(df_f['Tasa_Retencion'].mean(), color='red', ls='--', lw=1)
    ax.set_title('Retención diaria (histograma)', fontsize=10, fontweight='bold')

def g_pastel(ax, df_f, res_f):
    
    df_f_copia = df_f.copy()
    df_f_copia['Trimestre'] = 'T' + df_f_copia['Fecha'].dt.quarter.astype(str)
    por_trim = df_f_copia.groupby('Trimestre')['Ingresos'].sum()
    
    ax.pie(por_trim, labels=por_trim.index, autopct='%1.1f%%', textprops={'fontsize': 9},
        colors=sns.color_palette('viridis', len(por_trim)))
    ax.set_title('Ingresos por trimestre (pastel)', fontsize=10, fontweight='bold')

def g_area(ax, df_f, res_f):
    ax.fill_between(range(len(res_f)), res_f['Nuevos_Usuarios'], color='#52b788', alpha=0.7)
    ax.plot(range(len(res_f)), res_f['Nuevos_Usuarios'], color='#1b4332')
    ax.set_title('Nuevos usuarios por mes (área)', fontsize=10, fontweight='bold')
    ax.set_xticks(range(len(res_f)))
    ax.set_xticklabels(res_f['Etiqueta'], rotation=45, fontsize=8)

def g_boxplot(ax, df_f, res_f):
    datos_cajas = [g['Tasa_Retencion'].values for _, g in df_f.sort_values('Mes').groupby('Mes')]
    ax.boxplot(datos_cajas, patch_artist=True)
    ax.set_xticks(range(1, len(res_f) + 1))
    ax.set_xticklabels(res_f['Etiqueta'], rotation=45, fontsize=8)
    ax.set_title('Retención por mes (boxplot)', fontsize=10, fontweight='bold')
