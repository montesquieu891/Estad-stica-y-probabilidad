import streamlit as st
import pandas as pd
import numpy as np
import scipy.stats as stats
import plotly.express as px
import plotly.graph_objects as go
import plotly.figure_factory as ff
import math

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="Stats Solver (TP 1-9)", layout="wide", page_icon="🧬")

# --- MENÚ LATERAL (TUS 9 TPS) ---
with st.sidebar:
    st.title("🧬 Stats Solver")
    st.caption("Matemática D - Guía 2026")
    
    tp_seleccionado = st.radio(
        "Ir al Trabajo Práctico:",
        [
            "Home: Dashboard",
            "TP 1: Probabilidad y Espacios Muestrales",
            "TP 2: V.A. Discretas (Poisson/Binomial)",
            "TP 3: V.A. Continuas (Normal/Exp)",
            "TP 4: V.A. Bidimensionales (Conjuntas)",
            "TP 5: Suma de Variables y TCL",
            "TP 6: Muestreo y Estimadores (Pendiente)",
            "TP 7: Intervalos de Confianza",
            "TP 8: Test de Hipótesis",
            "TP 9: Regresión Lineal Simple"
        ]
    )
    st.divider()
    
    # --- CONTROL DE PROGRESO ---
    if 'progreso' not in st.session_state:
        st.session_state['progreso'] = "TP 1"
        
    st.selectbox(
        "🚩 Estoy estudiando:",
        ["TP 1", "TP 2", "TP 3", "TP 4", "TP 5", "TP 6", "TP 7", "TP 8", "TP 9"],
        key='progreso'
    )
    st.caption("Tu progreso se refleja en el Dashboard (Home).")

# --- HOME ---
if tp_seleccionado == "Home: Dashboard":
    st.title("Tablero de Comando - Cursada 2026")
    st.markdown("### 📚 Estado de Situación")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("TPs Totales", "9")
    col2.metric("Estado Actual", st.session_state['progreso'], "En curso")
    col3.metric("Herramientas", "Activas")
    
    st.info("Este entorno está calibrado según los PDFs de tu cátedra (Matemática D).")

    st.divider()
    st.subheader("📋 Temario - Checklist de Avance")
    
    # Listas de temas y función para persistencia
    temas_prob = [
        "Experimento aleatorio. Espacio Muestral. Eventos",
        "Definición axiomática y Propiedades",
        "Asignación de probabilidad (finitos/infinitos)",
        "Probabilidad condicional, Bayes, Independencia",
        "V.A. Discretas (Binomial, Poisson, Generalidades)",
        "V.A. Continuas (Normal, Exp, Uniforme, Generalidades)",
        "Distribución conjunta (Caso discreto)",
        "Sumas y promedios. TCL"
    ]
    temas_est = [
        "Estadística Descriptiva e Inferencial (Puntual)",
        "Estimación por Intervalos (Media, Prop, Var)",
        "Test de Hipótesis (Media, Prop, Var, P-valor)",
        "Regresión Lineal Simple (Intervalos, Predicción)"
    ]

    def render_checklist(temas, prefijo):
        for i, tema in enumerate(temas):
            st.checkbox(tema, key=f"{prefijo}_{i}")

    col_tem1, col_tem2 = st.columns(2)
    
    with col_tem1:
        st.markdown("##### 🎲 Probabilidades")
        render_checklist(temas_prob, "prob")

    with col_tem2:
        st.markdown("##### 📊 Estadística")
        render_checklist(temas_est, "est")

    st.divider()
    st.subheader("🔗 Links Útiles")
    l1, l2, l3 = st.columns(3)
    l1.link_button("🎓 Campus Virtual", "https://campus.tu-universidad.edu.ar")
    l2.link_button("📚 Doc. SciPy", "https://docs.scipy.org/doc/scipy/reference/stats.html")
    l3.link_button("📂 Drive Material", "https://drive.google.com/drive/folders/1WF2mmOzmtxZQpvnOXCh_YoT_fM5sGGN9")

# --- TP 1: PROBABILIDAD ---
elif tp_seleccionado == "TP 1: Probabilidad y Espacios Muestrales":
    st.header("TP 1: Espacios Muestrales y Probabilidad")
    st.markdown("Herramientas para conteo y cálculo básico de probabilidades.")
    
    tab1, tab2 = st.tabs(["🧮 Calculadora Combinatoria", "🎲 Bayes"])
    
    with tab1:
        c1, c2 = st.columns(2)
        n = c1.number_input("Total de elementos (n)", 1, 100, 10)
        k = c2.number_input("Elementos a elegir (k)", 1, n, 2)
        
        # Cálculos
        perm = math.perm(n, k)
        comb = math.comb(n, k)
        
        st.write("---")
        col_res1, col_res2 = st.columns(2)
        col_res1.metric(f"Permutaciones P({n},{k})", f"{perm:,}", help="Importa el orden")
        col_res2.metric(f"Combinaciones C({n},{k})", f"{comb:,}", help="No importa el orden")

    with tab2:
        st.subheader("Teorema de Bayes / Probabilidad Total")
        st.latex(r"P(A|B) = \frac{P(B|A) \cdot P(A)}{P(B)}")
        # (Aquí puedes reutilizar la calculadora de Bayes si la necesitas)

# --- TP 2: DISCRETAS ---
elif tp_seleccionado == "TP 2: V.A. Discretas (Poisson/Binomial)":
    st.header("TP 2: Modelos Discretos")
    
    tipo = st.selectbox("Modelo", ["Binomial", "Poisson", "Hipergeométrica"])
    
    if tipo == "Poisson":
        st.markdown("**Ideal para:** Llegada de pacientes, llamadas por hora, bacterias en agua.")
        lam = st.number_input("Lambda (λ) - Tasa promedio", value=5.0)
        k = st.number_input("k - Cantidad de eventos", value=3)
        
        prob_exacta = stats.poisson.pmf(k, lam)
        prob_acum = stats.poisson.cdf(k, lam)
        
        c1, c2 = st.columns(2)
        c1.metric(f"P(X = {k})", f"{prob_exacta:.4f}")
        c2.metric(f"P(X ≤ {k})", f"{prob_acum:.4f}")
        
    elif tipo == "Binomial":
        n = st.number_input("n (Intentos)", 1, 100, 10)
        p = st.number_input("p (Probabilidad éxito)", 0.0, 1.0, 0.5)
        k = st.number_input("k (Éxitos)", 0, n, 5)
        
        st.metric(f"P(X={k})", f"{stats.binom.pmf(k,n,p):.4f}")

# --- TP 3: CONTINUAS ---
elif tp_seleccionado == "TP 3: V.A. Continuas (Normal/Exp)":
    st.header("TP 3: Modelos Continuos")
    
    tab1, tab2 = st.tabs(["🔔 Normal (Gauss)", "📉 Exponencial"])
    
    with tab1:
        st.subheader("Calculadora Normal")
        c1, c2, c3 = st.columns(3)
        mu = c1.number_input("Media (μ)", value=100.0)
        sigma = c2.number_input("Desvío (σ)", value=15.0)
        x_val = c3.number_input("Valor X", value=115.0)
        
        z = (x_val - mu) / sigma
        prob = stats.norm.cdf(x_val, mu, sigma)
        
        st.write("---")
        m1, m2, m3 = st.columns(3)
        m1.metric("Z-Score", f"{z:.2f}")
        m2.metric(f"P(X < {x_val})", f"{prob:.4f}")
        m3.metric(f"P(X > {x_val})", f"{1-prob:.4f}")

# --- TP 4: BIDIMENSIONALES ---
elif tp_seleccionado == "TP 4: V.A. Bidimensionales (Conjuntas)":
    st.header("TP 4: Variables Aleatorias Conjuntas")
    st.markdown("""
    **Conceptos Clave:**
    * **Independencia:** $f(x,y) = f_X(x) \cdot f_Y(y)$
    * **Covarianza:** $Cov(X,Y) = E[XY] - E[X]E[Y]$
    """)
    st.info("📝 Para este TP, usa Python como calculadora de matrices si tienes tablas de probabilidad conjunta.")
    
    st.subheader("Calculadora Rápida de Covarianza")
    x_input = st.text_input("Valores X (separados por coma)", "1, 2, 3")
    y_input = st.text_input("Valores Y (separados por coma)", "2, 4, 6")
    
    if x_input and y_input:
        try:
            x = np.array([float(i) for i in x_input.split(',') if i.strip()])
            y = np.array([float(i) for i in y_input.split(',') if i.strip()])
            if len(x) == len(y):
                cov = np.cov(x, y)[0][1]
                corr = np.corrcoef(x, y)[0][1]
                c1, c2 = st.columns(2)
                c1.metric("Covarianza (Muestral)", f"{cov:.2f}")
                c2.metric("Correlación (Pearson)", f"{corr:.4f}")
            else:
                st.error("Los vectores deben tener el mismo largo.")
        except:
            st.warning("Revisa el formato de entrada.")

# --- TP 5: SUMA DE VARIABLES ---
elif tp_seleccionado == "TP 5: Suma de Variables y TCL":
    st.header("TP 5: Propiedades de la Suma y TCL")
    st.markdown("Útil para ejercicios de 'Ingreso Total', 'Peso del lote', etc.")
    
    st.latex(r"Si~Y = \sum X_i \rightarrow E[Y] = \sum E[X_i] ~y~ Var(Y) = \sum Var(X_i) ~(si~indep.)")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Suma de Normales Independientes")
        n_vars = st.number_input("Cantidad de variables sumadas", 1, 100, 3)
        mu_i = st.number_input("Media de cada una (μ)", value=10.0)
        sigma_i = st.number_input("Desvío de cada una (σ)", value=2.0)
        
        mu_total = n_vars * mu_i
        sigma_total = np.sqrt(n_vars * (sigma_i**2)) # Raíz de la suma de varianzas
        
        st.success(f"**Nueva Variable Suma:** $S \sim N({mu_total}, {sigma_total:.2f}^2)$")

# --- TP 6: MUESTREO (Estimado) ---
elif tp_seleccionado == "TP 6: Muestreo y Estimadores (Pendiente)":
    st.header("TP 6: Muestreo y Estimadores")
    st.warning("⚠️ No se encontró archivo PDF para TP 6. Espacio reservado.")
    st.markdown("Probablemente incluya: Propiedades de los estimadores (Insesgamiento, Eficiencia) y Distribuciones de Muestreo.")

# --- TP 7: INTERVALOS ---
elif tp_seleccionado == "TP 7: Intervalos de Confianza":
    st.header("TP 7: Estimación por Intervalos")
    
    caso = st.selectbox("Parámetro a Estimar", ["Media (σ desconocido)", "Media (σ conocido)", "Proporción", "Varianza"])
    
    if "Media" in caso:
        c1, c2, c3, c4 = st.columns(4)
        x_bar = c1.number_input("Media Muestral (x̄)", value=50.0)
        s = c2.number_input("Desvío (s)", value=5.0)
        n = c3.number_input("Muestra (n)", value=30)
        conf = c4.number_input("Confianza (1-α)", 0.90, 0.99, 0.95)
        
        if st.button("Calcular IC"):
            alpha = 1 - conf
            if "desconocido" in caso:
                critico = stats.t.ppf(1 - alpha/2, df=n-1)
                error = critico * (s / np.sqrt(n))
            else:
                critico = stats.norm.ppf(1 - alpha/2)
                error = critico * (s / np.sqrt(n))
                
            st.success(f"Intervalo: [{x_bar - error:.4f} ; {x_bar + error:.4f}]")

# --- TP 8: TEST HIPÓTESIS ---
elif tp_seleccionado == "TP 8: Test de Hipótesis":
    st.header("TP 8: Prueba de Hipótesis")
    
    st.latex(r"Z_{obs} = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}")
    
    c1, c2, c3 = st.columns(3)
    mu0 = c1.number_input("H0: μ =", value=100.0)
    xbar = c2.number_input("Muestra: x̄ =", value=98.0)
    n = c3.number_input("Muestra: n =", value=40)
    sigma = c1.number_input("Desvío (σ)", value=10.0)
    alpha = c2.number_input("Significancia (α)", value=0.05)
    
    z_score = (xbar - mu0) / (sigma / np.sqrt(n))
    p_value = 2 * (1 - stats.norm.cdf(abs(z_score))) # Bilateral simple
    
    st.metric("Estadístico Z", f"{z_score:.4f}")
    st.metric("P-Valor", f"{p_value:.4f}")
    
    if p_value < alpha:
        st.error(f"Rechazo H0 (P-valor < {alpha})")
    else:
        st.success(f"No Rechazo H0 (P-valor > {alpha})")

# --- TP 9: REGRESIÓN ---
elif tp_seleccionado == "TP 9: Regresión Lineal Simple":
    st.header("TP 9: Regresión Lineal")
    st.markdown("Análisis de relación entre dos variables.")
    
    # Opción 1: Carga de Archivo
    uploaded_file = st.file_uploader("Cargar archivo (Excel o CSV)", type=["csv", "xlsx", "xls"])
    df = None

    if uploaded_file:
        try:
            if uploaded_file.name.endswith('.csv'):
                # Configuración para CSV (Separador y Decimales)
                c_sep, c_dec = st.columns(2)
                sep = c_sep.selectbox("Separador de columnas", [",", ";"], index=0, help="Prueba cambiar esto si ves una sola columna.")
                dec = c_dec.selectbox("Separador decimal", [".", ","], index=0)
                df = pd.read_csv(uploaded_file, sep=sep, decimal=dec)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.write("Vista previa:", df.head(3))
            
            # Selección de columnas
            cols = df.columns.tolist()
            c_x = st.selectbox("Columna X (Independiente)", cols, index=0)
            c_y = st.selectbox("Columna Y (Dependiente)", cols, index=1 if len(cols) > 1 else 0)
            
            df = df[[c_x, c_y]].rename(columns={c_x: 'X', c_y: 'Y'})
            
        except Exception as e:
            st.error(f"Error leyendo el archivo: {e}")

    # Opción 2: Carga Manual (si no hay archivo cargado)
    if df is None:
        ejemplo = "20,28\n25,25\n30,21\n35,18\n40,15\n45,13\n50,10\n55,8"
        datos = st.text_area("O pega tus datos X,Y aquí:", ejemplo, height=150)
        
        if datos:
            try:
                pts = [list(map(float, line.split(','))) for line in datos.split('\n') if ',' in line]
                df = pd.DataFrame(pts, columns=['X', 'Y'])
            except Exception as e:
                st.error(f"Error en el formato de datos: {e}")

    # Procesamiento Común
    if df is not None and not df.empty:
        try:
            # Limpieza de tipos
            df['X'] = pd.to_numeric(df['X'], errors='coerce')
            df['Y'] = pd.to_numeric(df['Y'], errors='coerce')
            df = df.dropna()

            # Ajuste Lineal
            res = stats.linregress(df['X'], df['Y'])
            
            # Resultados
            c1, c2, c3 = st.columns(3)
            c1.metric("Pendiente (b1)", f"{res.slope:.4f}")
            c2.metric("Ordenada (b0)", f"{res.intercept:.4f}")
            c3.metric("R²", f"{res.rvalue**2:.4f}")
            
            st.latex(f"\\hat{{y}} = {res.intercept:.2f} + {res.slope:.2f}x")
            
            # Gráfico
            fig = px.scatter(df, x='X', y='Y', title="Diagrama de Dispersión y Ajuste")
            x_range = np.linspace(df['X'].min(), df['X'].max(), 100)
            y_pred = res.intercept + res.slope * x_range
            fig.add_trace(go.Scatter(x=x_range, y=y_pred, mode='lines', name='Regresión', line=dict(color='red')))
            st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e:
            st.error(f"Error en el cálculo: {e}")

st.divider()
st.caption("Stats Solver v2.0 | Adaptado a PDFs Matemática D 2025")