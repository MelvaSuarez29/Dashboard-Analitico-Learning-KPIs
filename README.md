<h1 align="center">ESCUELA POLITÉCNICA NACIONAL </h1>
<h2 align="center">ESCUELA DE FORMACIÓN DE TECNÓLOGOS </h2>
<h3 align="center">ANÁLISIS DE DATOS </h3>
<h2 align="center">ESFOT Learning – Balanced Scorecard</h2>
<p align="center">

> **Estudiante:** Melva Patricia Suarez C.  
> **Asignatura:** Análisis de Datos - TDSD353  
> **Lenguaje:** Python

<b>Dashboard analítico de usuarios, retención e ingresos 2025</b><br>
Aplicación de escritorio en Python con Pandas, Tkinter, Matplotlib y Seaborn

</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-Análisis%20de%20datos-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/Tkinter-Interfaz%20gráfica-4c51d6" alt="Tkinter">
  <img src="https://img.shields.io/badge/Matplotlib%20%2B%20Seaborn-Gráficos-11557c" alt="Matplotlib y Seaborn">
</p>

## 📝 Descripción

**ESFOT Learning – Balanced Scorecard** es un dashboard analítico que permite visualizar y analizar el desempeño de la plataforma de formación ESFOT Learning durante 2025. A partir de un archivo CSV con datos diarios, la aplicación calcula indicadores clave (KPI), genera seis tipos de gráficos y redacta de forma automática un análisis con hallazgos y recomendaciones para la gerencia.

El proyecto responde a preguntas como:

- ¿Qué mes tuvo más ingresos?
- ¿Cuándo crecieron más los usuarios?
- ¿Existe relación entre usuarios activos e ingresos?
- ¿Mejoró o empeoró la retención durante el año?
- ¿Qué día de la semana genera más ingresos?

## 📍Características

- **Carga automática del CSV** al abrir la aplicación, o selección manual con el botón _Cargar otro CSV_.
- **4 tarjetas de KPI**: usuarios activos, nuevos usuarios, retención promedio e ingresos acumulados.
- **6 tipos de gráfico**: barras, líneas, histograma, pastel (dona), área y boxplot.
- **Menú lateral** con 6 secciones: Resumen general, Ingresos, Usuarios, Retención, Análisis y Datos.
- **Filtro por rango de meses** que recalcula KPI, gráficos, análisis y tabla.
- **Análisis automático** con respuestas, hallazgo adicional y recomendaciones.
- **Tabla de datos mensuales** con el resumen usado en los gráficos.
- **Barra de herramientas de Matplotlib** para acercar, mover y guardar cada gráfico.

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso en el proyecto                                    |
| ---------- | ----------------------------------------------------- |
| Python     | Lenguaje principal                                    |
| Pandas     | Lectura del CSV, agrupaciones y cálculos              |
| NumPy      | Regresión lineal de la tendencia y cálculos numéricos |
| Tkinter    | Interfaz gráfica (ventana, menú, tarjetas, tabla)     |
| Matplotlib | Gráficos incrustados en la ventana                    |
| Seaborn    | Estilo de los gráficos y paleta de colores            |

## 📊 Dataset

Archivo: `ESFOT_LEARNING_2025.csv`

Contiene **365 registros diarios** del año 2025 con las siguientes columnas:

| Columna            | Descripción                                | Tipo     |
| ------------------ | ------------------------------------------ | -------- |
| `Fecha`            | Día del registro (2025-01-01 a 2025-12-31) | Fecha    |
| `Usuarios_Activos` | Usuarios activos ese día                   | Entero   |
| `Nuevos_Usuarios`  | Usuarios que se registraron ese día        | Entero   |
| `Tasa_Retencion`   | Proporción de usuarios retenidos (0 a 1)   | Decimal  |
| `Ingresos`         | Ingresos generados ese día (USD)           | Numérico |

## 📁 Estructura del proyecto

```
esfot_dashboard/
│
├── .vscode/
│   └── settings.json             Configuración del entorno de VS Code
├── data/
│   └── ESFOT_LEARNING_2025.csv   Dataset con los datos históricos
├── dashboard_esfot.py            Código fuente de la aplicación
└── README.md                     Documentación del proyecto
```

## ✅ Requisitos

- **Python 3.10 o superior** (se recomienda la distribución **Anaconda**, que ya incluye las librerías y Tkinter).
- Librerías: `pandas`, `numpy`, `matplotlib`, `seaborn`.
- Tkinter (incluido en Anaconda y en el instalador oficial de Python para Windows y Mac).
- Probado con Python 3.12.

## 🚀 Instalación y ejecución paso a paso

### Opción A: Visual Studio Code con Anaconda (recomendada)

1. **Descarga el proyecto** y colócalo en una carpeta, por ejemplo `esfot_dashboard`, con `dashboard_v3.py` y `ESFOT_LEARNING_2025.csv` dentro.
2. **Abre la carpeta en VS Code**: _File → Open Folder_ y elige `esfot_dashboard`.
3. **Instala la extensión de Python** de Microsoft (pestaña de extensiones).
4. **Selecciona el intérprete de Anaconda**: presiona `Ctrl + Shift + P`, escribe `Python: Select Interpreter` y elige el entorno `base` (la ruta incluye `anaconda3`).
5. **Abre la terminal** de VS Code con `` Ctrl + ` `` y verifica que muestre `(base)` al inicio.
6. **Comprueba Tkinter**:
   ```bash
   python -m tkinter
   ```
   Debe abrirse una ventana pequeña de prueba. Ciérrala.
7. **Ejecuta la aplicación**:
   ```bash
   python dashboard_esfot.py
   ```

### Opción B: Python instalado desde python.org

1. **Instala Python** desde [python.org/downloads](https://www.python.org/downloads/) y marca la casilla **Add python.exe to PATH**.
2. **Verifica la instalación**:
   ```bash
   python --version
   ```
3. **Ve a la carpeta del proyecto**:
   ```bash
   cd ruta/a/esfot_dashboard
   ```
4. **Crea y activa un entorno virtual** (opcional, recomendado):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
   En Mac o Linux: `source venv/bin/activate`
5. **Instala las librerías**:
   ```bash
   python -m pip install pandas numpy matplotlib seaborn
   ```
6. **Comprueba Tkinter**:
   ```bash
   python -m tkinter
   ```
7. **Ejecuta la aplicación**:
   ```bash
   python dashboard_esfot.py
   ```

## 🖥️ Guía de uso de la aplicación

1. Al abrir, la aplicación **carga el CSV** de la carpeta. Si no lo encuentra, muestra el explorador de archivos para elegirlo.
2. Revisa las **4 tarjetas de KPI** en la parte superior.
3. Usa el **menú lateral** para cambiar de sección:

| Sección         | Contenido                                                   |
| --------------- | ----------------------------------------------------------- |
| Resumen general | Los 6 gráficos juntos                                       |
| Ingresos        | Barras (ingresos por mes) y pastel (ingresos por trimestre) |
| Usuarios        | Líneas (activos y nuevos) y área (nuevos por mes)           |
| Retención       | Histograma y boxplot de la retención                        |
| Análisis        | Respuestas automáticas y recomendaciones                    |
| Datos           | Tabla del resumen mensual                                   |

4. Para **filtrar por meses**, elige el rango en _Rango de meses_ (desde y hasta) y pulsa **Aplicar filtro**. Se necesitan al menos 3 meses para generar gráficos y análisis.
5. Con la **barra de herramientas** bajo los gráficos puedes acercar, desplazar y guardar la imagen.

## ⚙️ Cómo se procesan los datos

Los datos diarios se resumen por mes con reglas distintas según el tipo de variable:

| Variable           | Agregación mensual | Motivo                                                 |
| ------------------ | ------------------ | ------------------------------------------------------ |
| `Usuarios_Activos` | **Promedio**       | Es una "foto" diaria; sumarla daría cifras sin sentido |
| `Nuevos_Usuarios`  | **Suma**           | Es una cantidad que se acumula día a día               |
| `Ingresos`         | **Suma**           | Es una cantidad que se acumula día a día               |
| `Tasa_Retencion`   | **Promedio**       | Es un porcentaje                                       |

Otros cálculos:

- **Crecimiento mensual:** variación porcentual frente al mes anterior (`pct_change`).
- **Correlación:** coeficiente de Pearson entre usuarios activos e ingresos (datos diarios).
- **Tendencia de la retención:** pendiente de una regresión lineal sobre el promedio mensual.
- **Medias móviles de 7 días:** suavizan las fluctuaciones diarias en el gráfico de líneas.

## 📈 Indicadores y gráficos

**KPI de las tarjetas**

| KPI                           | Cálculo                           |
| ----------------------------- | --------------------------------- |
| Usuarios activos (último día) | Valor del último día del rango    |
| Nuevos usuarios (total)       | Suma de nuevos usuarios del rango |
| Retención promedio            | Promedio de la tasa de retención  |
| Ingresos acumulados           | Suma de ingresos del rango        |

**Gráficos**

| Gráfico       | Variable                  | Por qué se eligió                                 |
| ------------- | ------------------------- | ------------------------------------------------- |
| Barras        | Ingresos por mes          | Compara una cantidad entre categorías (meses)     |
| Líneas        | Usuarios activos y nuevos | Muestra la evolución en el tiempo con dos escalas |
| Histograma    | Retención diaria          | Muestra cómo se distribuyen los valores           |
| Pastel (dona) | Ingresos por trimestre    | Muestra la participación de cada trimestre        |
| Área          | Nuevos usuarios por mes   | Resalta el volumen acumulado y su evolución       |
| Boxplot       | Retención por mes         | Compara la dispersión de la retención entre meses |

## 🔎 Resultados del análisis

Resultados obtenidos con el dataset completo de 2025:

| KPI                           | Valor     |
| ----------------------------- | --------- |
| Usuarios activos (último día) | 3,742     |
| Nuevos usuarios (total)       | 32,703    |
| Retención promedio            | 84.3 %    |
| Ingresos acumulados           | $ 728,342 |

**Hallazgos**

- **Mes con más ingresos:** noviembre, $82,747 (36.3 % sobre el promedio mensual).
- **Mayor crecimiento de usuarios activos:** abril, +12.3 % frente a marzo.
- **Mes con más nuevos usuarios:** noviembre, 4,014 altas.
- **Relación usuarios activos – ingresos:** correlación r = 0.705, positiva y fuerte (R² = 49.7 %).
- **Retención:** estable durante el año, sin mejora ni deterioro significativos.
- **Patrón semanal:** el jueves es el mejor día en ingresos ($2,170 promedio) y el domingo el más débil ($1,852).

**Recomendaciones generadas**

- Probar acciones para subir la retención, como gamificación y tutorías.
- Reforzar las campañas de captación, sobre todo al cierre del año.
- Priorizar la activación y reactivación de usuarios, porque los ingresos dependen de ellos.
- Lanzar promociones o contenido nuevo el domingo, el día más débil.

## 💻 Estructura del código

El script `dashboard_esfot.py` se organiza en bloques:

| Bloque                 | Contenido                                                                                                                   |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Librerías y constantes | Importaciones, nombres de días y meses, paleta de colores                                                                   |
| Carga de datos         | `cargar_datos()`: lee el CSV y crea el resumen mensual                                                                      |
| KPI y análisis         | `calcular_kpis()` y `generar_analisis()`                                                                                    |
| Gráficos               | Una función por tipo (`g_barras`, `g_lineas`, `g_hist`, `g_pastel`, `g_area`, `g_boxplot`) y `degradado()` para los colores |
| Secciones y filtro     | `dibujar_seccion()`, `filtrar_meses()`, `actualizar()` y `mostrar()`                                                        |
| Carga del CSV          | `abrir_csv()`                                                                                                               |
| Interfaz               | Ventana, menú lateral, panel de filtro, tarjetas, pestañas y tabla                                                          |

## ⚠️ Limitaciones

- El análisis cubre **un solo año**, por lo que no se puede confirmar estacionalidad anual.
- La correlación entre usuarios activos e ingresos **no implica causalidad**.
- El texto del análisis es **automático**: se genera con reglas, no reemplaza una interpretación propia.
- Tkinter no permite esquinas redondeadas ni sombras; el diseño es una aproximación visual.

---

> **\*Desarrollado por:** Melva Suárez C.\*  
> **\*Link del repositorio:** Dashboard-Analitico-Learning-KPIs\*  
> _El proyecto académico fue desarrollado con fines educativos consiste en un dashboard interactivo (Balanced Scorecard) que procesa datos históricos para calcular KPIs clave (usuarios activos, retención e ingresos) y generar seis tipos de gráficos estadísticos_.
