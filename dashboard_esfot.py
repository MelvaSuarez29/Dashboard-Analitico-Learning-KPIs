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


print("-" * 50 + " librerías, colores y carga de datos " + "-" * 50)

dias = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
meses_es = {1: 'Ene', 2: 'Feb', 3: 'Mar', 4: 'Abr', 5: 'May', 6: 'Jun',
            7: 'Jul', 8: 'Ago', 9: 'Sep', 10: 'Oct', 11: 'Nov', 12: 'Dic'}

c_lateral = "#070064"  
c_activo = "#2563eb"   
c_fondo = "#f1f5f9"    
c_texto = "#ffffff"    
c_kpi = ["#06b6d4", "#10b981", "#f59e0b", "#ec4899"]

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
    df_ordenado = df_f.sort_values('Fecha')
    return [('USUARIOS ACTIVOS (último día)', f"{int(df_ordenado['Usuarios_Activos'].iloc[-1]):,}"),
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

print("-" * 50 + " secciones del menú, filtro y carga del CSV " + "-" * 50)

def dibujar_seccion(fig, seccion, df_f, res_f):
    fig.clear()
    sns.set_theme(style='whitegrid')
    if seccion == 'Resumen general':
        ax = fig.subplots(2, 3).flatten()
        for a, g in zip(ax, [g_barras, g_lineas, g_hist, g_pastel, g_area, g_boxplot]):
            g(a, df_f, res_f)
    else:
        pares = {'Ingresos': [g_barras, g_pastel],
                'Usuarios': [g_lineas, g_area],
                'Retención': [g_hist, g_boxplot]}
        ax = fig.subplots(1, 2)
        for a, g in zip(ax, pares[seccion]):
            g(a, df_f, res_f)
    fig.tight_layout()

def filtrar_meses():
    etiquetas = list(datos['resumen']['Etiqueta'])
    a, b = sorted((etiquetas.index(cb_desde.get()), etiquetas.index(cb_hasta.get())))
    res_f = datos['resumen'].iloc[a:b + 1].reset_index(drop=True)
    df_f = datos['df'][datos['df']['Mes'].isin(res_f['Mes'])].reset_index(drop=True)
    return df_f, res_f

def actualizar():
    if 'df' not in datos:
        return
    df_f, res_f = filtrar_meses()

    for w in frame_kpi.winfo_children():
        w.destroy()
    for (titulo, valor), color in zip(calcular_kpis(df_f), c_kpi):
        tarjeta = tk.Frame(frame_kpi, bg='white')
        tarjeta.pack(side='left', expand=True, fill='x', padx=6)
        tk.Frame(tarjeta, bg=color, height=5).pack(fill='x')
        tk.Label(tarjeta, text=titulo, bg='white', fg='#6c757d', font=('Segoe UI', 8, 'bold')).pack(pady=(8, 0))
        tk.Label(tarjeta, text=valor, bg='white', fg='#1b263b', font=('Segoe UI', 20, 'bold')).pack(pady=(0, 8))

    texto_analisis.delete('1.0', 'end')
    texto_analisis.insert('end', generar_analisis(df_f, res_f))

    tabla.delete(*tabla.get_children())
    for _, f in res_f.iterrows():
        tabla.insert('', 'end', values=[f['Etiqueta'], f"{f['Usuarios_Activos']:.0f}", f"{f['Nuevos_Usuarios']:.0f}",
                                        f"{f['Tasa_Retencion']:.1%}", f"{f['Ingresos']:,.0f}"])
    mostrar(datos['seccion'])

def mostrar(seccion):
    datos['seccion'] = seccion
    for nombre, boton in botones.items():
        boton.config(bg=c_activo if nombre == seccion else c_lateral)
    for panel in (panel_graficos, panel_analisis, panel_datos):
        panel.pack_forget()
    if seccion == 'Análisis':
        panel_analisis.pack(fill='both', expand=True)
    elif seccion == 'Datos':
        panel_datos.pack(fill='both', expand=True)
    else:
        panel_graficos.pack(fill='both', expand=True)
        if 'df' in datos:
            df_f, res_f = filtrar_meses()
            if len(res_f) >= 3:
                dibujar_seccion(fig, seccion, df_f, res_f)
            else:
                fig.clear()
                ax = fig.subplots()
                ax.text(0.5, 0.5, 'Selecciona al menos 3 meses\npara visualizar los gráficos', 
                        ha='center', va='center', fontsize=12, color='gray')
                ax.axis('off')
            canvas.draw()

def abrir_csv(ruta=None):
    if ruta is None:
        ruta = filedialog.askopenfilename(filetypes=[('CSV', '*.csv'), ('Todos', '*.*')])
    if not ruta:
        return
    try:
        df_csv, resumen_men = cargar_datos(ruta)
    except Exception as e:
        messagebox.showerror('Error al cargar el archivo', str(e))
        return
    datos['df'] = df_csv
    datos['resumen'] = resumen_men
    etiquetas = list(resumen_men['Etiqueta'])
    cb_desde['values'] = etiquetas
    cb_hasta['values'] = etiquetas
    cb_desde.set(etiquetas[0])
    cb_hasta.set(etiquetas[-1])
    actualizar()

print("-" * 50 + "ventana, menú lateral, contenido e inicio " + "-" * 50)

ventana = tk.Tk()
ventana.title('ESFOT Learning - Panel de control')
ventana.geometry('1320x800')
ventana.configure(bg=c_fondo)
datos = {'seccion': 'Resumen general'}

lateral = tk.Frame(ventana, bg=c_lateral, width=210)
lateral.pack(side='left', fill='y')
lateral.pack_propagate(False)
tk.Label(lateral, text='ESFOT\nLearning', bg=c_lateral, fg='white',
         font=('Segoe UI', 18, 'bold')).pack(pady=(25, 5))
# Se cambió el color del subtítulo a un celeste claro para que resalte
tk.Label(lateral, text='Balanced Scorecard 2025', bg=c_lateral, fg='#93c5fd',
         font=('Segoe UI', 9)).pack(pady=(0, 25))

botones = {}
for nombre in ['Resumen general', 'Ingresos', 'Usuarios', 'Retención', 'Análisis', 'Datos']:
    botones[nombre] = tk.Button(lateral, text=nombre, anchor='w', padx=22, bg=c_lateral, fg=c_texto,
                                activebackground=c_activo, activeforeground='white', relief='flat',
                                font=('Segoe UI', 11), cursor='hand2', command=lambda n=nombre: mostrar(n))
    botones[nombre].pack(fill='x', pady=1, ipady=6)

tk.Label(lateral, text='Rango de meses', bg=c_lateral, fg='#93c5fd', font=('Segoe UI', 9)).pack(pady=(30, 4))
cb_desde = ttk.Combobox(lateral, state='readonly', width=10)
cb_desde.pack()
tk.Label(lateral, text='hasta', bg=c_lateral, fg='#93c5fd', font=('Segoe UI', 8)).pack(pady=2)
cb_hasta = ttk.Combobox(lateral, state='readonly', width=10)
cb_hasta.pack()

# Botón de filtro cambiado a Azul Oscuro
tk.Button(lateral, text='Aplicar filtro', bg='#1d4ed8', fg='white', relief='flat', font=('Segoe UI', 10, 'bold'),
          cursor='hand2', command=actualizar).pack(pady=(14, 6), ipadx=12, ipady=3)
# Botón de cargar CSV cambiado a Azul Medio
tk.Button(lateral, text='Cargar otro CSV', bg='#3b82f6', fg='white', relief='flat', font=('Segoe UI', 9),
          cursor='hand2', command=abrir_csv).pack(ipadx=8, ipady=2)

contenido = tk.Frame(ventana, bg=c_fondo)
contenido.pack(side='left', fill='both', expand=True, padx=10, pady=10)

frame_kpi = tk.Frame(contenido, bg=c_fondo)
frame_kpi.pack(fill='x', pady=(0, 10))

panel_graficos = tk.Frame(contenido, bg='white')
fig = Figure(figsize=(11, 6), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=panel_graficos)
canvas.get_tk_widget().pack(fill='both', expand=True)
NavigationToolbar2Tk(canvas, panel_graficos).pack(side='bottom', fill='x')

panel_analisis = tk.Frame(contenido, bg='white')
texto_analisis = tk.Text(panel_analisis, wrap='word', font=('Consolas', 12), bd=0, padx=20, pady=15)
texto_analisis.pack(fill='both', expand=True)

panel_datos = tk.Frame(contenido, bg='white')
columnas = ['Mes', 'Usuarios activos', 'Nuevos usuarios', 'Retención', 'Ingresos']
tabla = ttk.Treeview(panel_datos, columns=columnas, show='headings')
for c in columnas:
    tabla.heading(c, text=c)
    tabla.column(c, width=140)
    
scroll_y = ttk.Scrollbar(panel_datos, orient='vertical', command=tabla.yview)
tabla.configure(yscrollcommand=scroll_y.set)
scroll_y.pack(side='right', fill='y')
tabla.pack(fill='both', expand=True)

try:
    abrir_csv('data/ESFOT_LEARNING_2025.csv')
except FileNotFoundError:
    abrir_csv()

ventana.mainloop()