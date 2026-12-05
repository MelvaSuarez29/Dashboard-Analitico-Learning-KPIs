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
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk

import seaborn as sns


print("-" * 50 + " librerías, colores y carga de datos " + "-" * 50)

dias = ['Lunes', 'Martes', 'Miercoles', 'Jueves', 'Viernes', 'Sabado', 'Domingo']
meses_es = {1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril', 5: 'Mayo', 6: 'Junio',
            7: 'Julio', 8: 'Agosto', 9: 'Septiembre', 10: 'Octubre', 11: 'Noviembre', 12: 'Diciembre'}
c_lateral = '#171f33'
c_panel = '#1d2740'
c_borde = '#36425f'
c_activo = '#4c51d6'
c_brillo = '#8186f5'
c_fondo = '#eef1f7'
c_texto = '#e6e9f2'
c_kpi = ['#5b5bd6', '#2ecc9a', '#f4a93c', '#d63a8c']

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

print("-" * 50 + " KPIs, análisis y generación de gráficos " + "-" * 50)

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
                f"({res_f.loc[i, 'Ingresos'] / res_f['Ingresos'].mean() - 1:+.1%} sobre el promedio mensual).")
    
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
        texto.append('   - Reforzar la retención: seguimiento a usuarios inactivos y rutas de aprendizaje.')
    else:
        texto.append('   - La retención es estable: probar mejoras (gamificación, tutorías) para subirla.')
    if res_f['Nuevos_Usuarios'].iloc[-3:].mean() < res_f['Nuevos_Usuarios'].iloc[:3].mean():
        texto.append('   - La captación cae: invertir en marketing y alianzas académicas.')
    else:
        texto.append('   - Mantener las campañas de captación que funcionaron.')
    if r >= 0.6:
        texto.append('   - Los ingresos dependen de los usuarios activos: priorizar activación y reactivación.')
    texto.append(f"   - Lanzar promociones o contenido nuevo en {dias[ing_dia.idxmin()]}, el día más débil.")
    return '\n'.join(texto)

def degradado(ax, extension, color_abajo, color_arriba, recorte, transformacion=None):

    mapa = LinearSegmentedColormap.from_list('deg', [color_abajo, color_arriba])
    imagen = ax.imshow(np.linspace(0, 1, 64).reshape(-1, 1), extent=extension, origin='lower',
                    aspect='auto', cmap=mapa, zorder=2)
    if transformacion is None:
        imagen.set_clip_path(recorte)
    else:
        imagen.set_clip_path(recorte, transformacion)

def g_barras(ax, df_f, res_f):

    barras = ax.bar(range(len(res_f)), res_f['Ingresos'], color='none', width=0.7)
    for b in barras:
        degradado(ax, [b.get_x(), b.get_x() + b.get_width(), 0, b.get_height()], '#5a45b0', '#3b82d6', b)
    ax.set_xlim(-0.6, len(res_f) - 0.4)
    ax.set_ylim(0, res_f['Ingresos'].max() * 1.08)
    ax.set_title('Ingresos por mes \nGráfico: barras', fontsize=10, fontweight='bold')
    ax.set_xticks(range(len(res_f)))
    ax.set_xticklabels(res_f['Etiqueta'], rotation=45, ha='right', fontsize=8)

def g_lineas(ax, df_f, res_f):

    ax.plot(df_f['Fecha'], df_f['Usuarios_Activos'].rolling(7).mean(), 
            color="#4702a1", lw=1.2, label='Activos (media 7d)')
    eje2 = ax.twinx()
    eje2.plot(df_f['Fecha'], df_f['Nuevos_Usuarios'].rolling(7).mean(), 
            color="#4c82ff", lw=1.1, label='Nuevos (media 7d)')
    
    eje2.grid(False)
    ax.set_title('Usuarios activos y nuevos \nGráfico: líneas', fontsize=10, fontweight='bold')
    h1, l1 = ax.get_legend_handles_labels()
    h2, l2 = eje2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=8, loc='upper left')
    ax.tick_params(axis='x', rotation=30, labelsize=8)

def g_hist(ax, df_f, res_f):
    ax.hist(df_f['Tasa_Retencion'], bins=12, color="#7093F3", edgecolor='white')
    ax.axvline(df_f['Tasa_Retencion'].mean(), color="#E77D04", ls='--', lw=1.2)
    ax.set_title('Retención diaria \nGráfico: histograma', fontsize=10, fontweight='bold')

print("-" * 50 + " secciones del menú, filtro y carga del CSV " + "-" * 50)

def g_pastel(ax, df_f, res_f):
    por_trim = df_f.groupby('T' + df_f['Fecha'].dt.quarter.astype(str))['Ingresos'].sum()
    ax.pie(por_trim, labels=por_trim.index, autopct='%1.2f%%', pctdistance=0.70, textprops={'fontsize': 10},
        colors=sns.color_palette('Paired', len(por_trim)), wedgeprops={'width': 0.45, 'edgecolor': 'white'})
    ax.set_title('Ingresos por trimestre \nGráfico: pastel', fontsize=12, fontweight='bold')

def g_area(ax, df_f, res_f):
    x = range(len(res_f))
    area = ax.fill_between(x, res_f['Nuevos_Usuarios'], color='none')
    degradado(ax, [0, len(res_f) - 1, 0, res_f['Nuevos_Usuarios'].max()], '#3a9bbf', '#5ec27a', area.get_paths()[0], ax.transData)
    ax.set_xlim(0, len(res_f) - 1)
    ax.set_ylim(0, res_f['Nuevos_Usuarios'].max() * 1.05)
    ax.set_title('Nuevos usuarios por mes \nGráfico: área', fontsize=10, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(res_f['Etiqueta'], rotation=45, ha='right', fontsize=8)

def g_boxplot(ax, df_f, res_f):
    ax.boxplot([g['Tasa_Retencion'].values for _, g in df_f.groupby('Mes')], patch_artist=True,
            boxprops={'facecolor': "#a3f994"}, medianprops={'color': "#091ce6e5"})
    ax.set_xticks(range(1, len(res_f) + 1))
    ax.set_xticklabels(res_f['Etiqueta'], rotation=45, ha='right', fontsize=8)
    ax.set_title('Retención por mes \nGráfico: boxplot', fontsize=10, fontweight='bold')


def dibujar_seccion(fig, seccion, df_f, res_f):
    fig.clear()
    sns.set_theme(style='whitegrid', rc={'figure.facecolor': c_fondo, 'axes.facecolor': "#ffffffff"})
    fig.set_facecolor(c_fondo)

    if seccion == 'Resumen general':
        ax = fig.subplots(2, 3).flatten()
        for a, g in zip(ax, [g_barras, g_lineas, g_hist, g_pastel, g_area, g_boxplot]):
            g(a, df_f, res_f)
    else:
        pares = {'Ingresos': [g_barras, g_pastel],
                'Usuarios': [g_lineas, g_area],
                'Retención': [g_hist, g_boxplot]
                }
        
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
        tarjeta = tk.Frame(frame_kpi, bg='white', highlightthickness=1, highlightbackground='#dde2ee')
        tarjeta.pack(side='left', expand=True, fill='x', padx=8)
        tk.Frame(tarjeta, bg=color, height=6).pack(fill='x')
        tk.Label(tarjeta, text=titulo, bg='white', fg='#111827', font=('Segoe UI', 10)).pack(pady=(10, 0))
        tk.Label(tarjeta, text=valor, bg='white', fg='#0b1020', font=('Segoe UI', 24, 'bold')).pack(pady=(0, 10))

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
        boton.config(bg=c_activo if nombre == seccion else c_lateral,
                    highlightbackground=c_brillo if nombre == seccion else c_lateral)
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

print("-" * 50 + " diseño de la ventana principal y ejecución " + "-" * 50)

ventana = tk.Tk()
ventana.title('ESFOT Learning - Panel de control MS')
ventana.geometry('1350x790')
ventana.configure(bg=c_fondo)
datos = {'seccion': 'Resumen general'}

lateral = tk.Frame(ventana, bg=c_lateral, width=215)
lateral.pack(side='left', fill='y')
lateral.pack_propagate(False)

tk.Label(lateral, text='ESFOT\nLearning', bg=c_lateral, fg='white',
        font=('Segoe UI', 20, 'bold')).pack(pady=(30, 4))
tk.Label(lateral, text='Balanced Scorecard 2025', bg=c_lateral, fg='#8d97b5',
        font=('Segoe UI', 9)).pack(pady=(0, 30))

botones = {}
for nombre in ['Resumen general', 'Ingresos', 'Usuarios', 'Retención', 'Análisis', 'Datos']:
    botones[nombre] = tk.Button(lateral, text=nombre, anchor='w', padx=16, bg=c_lateral, fg=c_texto,
                                activebackground=c_activo, activeforeground='white', relief='flat', bd=0,
                                highlightthickness=2, highlightbackground=c_lateral, highlightcolor=c_brillo,
                                font=('Segoe UI', 12), cursor='hand2', command=lambda n=nombre: mostrar(n))
    botones[nombre].pack(fill='x', padx=12, pady=3, ipady=7)

filtro = tk.Frame(lateral, bg=c_panel, highlightthickness=1, highlightbackground=c_borde)
filtro.pack(fill='x', padx=14, pady=(34, 0))

tk.Label(filtro, text='Rango de meses', bg=c_panel, fg='white', font=('Segoe UI', 9)).pack(pady=(12, 4))
cb_desde = ttk.Combobox(filtro, state='readonly', width=11)
cb_desde.pack()

tk.Label(filtro, text='hasta', bg=c_panel, fg='white', font=('Segoe UI', 9)).pack(pady=3)
cb_hasta = ttk.Combobox(filtro, state='readonly', width=11)
cb_hasta.pack()

tk.Button(filtro, text='Aplicar filtro', bg=c_activo, fg='white', activebackground=c_brillo, relief='flat', bd=0,
        font=('Segoe UI', 11, 'bold'), cursor='hand2', command=actualizar).pack(pady=(14, 8), ipadx=14, ipady=4)

tk.Button(filtro, text='Cargar otro CSV', bg=c_panel, fg=c_brillo, activebackground=c_borde, relief='flat', bd=0,
        highlightthickness=1, highlightbackground=c_activo, font=('Segoe UI', 9), cursor='hand2',
        command=abrir_csv).pack(pady=(0, 14), ipadx=8, ipady=2)

tk.Label(lateral, text='Autor: Melva Suárez', bg=c_lateral, fg='#8d97b5', 
        font=('Segoe UI', 10)).pack(side='bottom', pady=20)

contenido = tk.Frame(ventana, bg=c_fondo)
contenido.pack(side='left', fill='both', expand=True, padx=14, pady=14)

frame_kpi = tk.Frame(contenido, bg=c_fondo)
frame_kpi.pack(fill='x', pady=(0, 10))

panel_graficos = tk.Frame(contenido, bg=c_fondo)
fig = Figure(figsize=(11, 6), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=panel_graficos)
canvas.get_tk_widget().pack(fill='both', expand=True)
NavigationToolbar2Tk(canvas, panel_graficos)

panel_analisis = tk.Frame(contenido, bg='white')
texto_analisis = tk.Text(panel_analisis, wrap='word', font=('Consolas', 12), bd=0, padx=20, pady=15)
texto_analisis.pack(fill='both', expand=True)

panel_datos = tk.Frame(contenido, bg='white')
columnas = ['Mes', 'Usuarios activos', 'Nuevos usuarios', 'Retención', 'Ingresos']
tabla = ttk.Treeview(panel_datos, columns=columnas, show='headings')

for c in columnas:
    tabla.heading(c, text=c)
    tabla.column(c, width=140)
tabla.pack(fill='both', expand=True)

try:
    abrir_csv('data/ESFOT_LEARNING_2025.csv')
except FileNotFoundError:
    abrir_csv()
ventana.mainloop()