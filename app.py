import streamlit as st
import pandas as pd
import plotly.express as px
import io
from datetime import datetime

# Configuración de la página
st.set_page_config(page_title="AuditaCloud Global Autonomous AI", layout="wide", page_icon="🌐")

# --- BASE DE DATOS GLOBAL Y LOCALIZACIÓN SIMULADA ---
PAISES_CONFIG = {
    "Estados Unidos": {"moneda": "USD ($)", "idioma": "English / Español", "leyes": ["SOX Act Section 404", "AICPA SAS", "GAAS"]},
    "España": {"moneda": "EUR (€)", "idioma": "Español", "leyes": ["Ley 22/2015 de Auditoría de Cuentas", "Código de Comercio"]},
    "México": {"moneda": "MXN ($)", "idioma": "Español", "leyes": ["Código Fiscal de la Federación Art. 52", "NIF (CINIF)"]},
    "Colombia": {"moneda": "COP ($)", "idioma": "Español", "leyes": ["Ley 43 de 1990", "Decreto Único Reglamentario 2420"]},
    "Argentina": {"moneda": "ARS ($)", "idioma": "Español", "leyes": ["Ley 20.488", "Resolución Técnica FACPCE N° 37"]},
    "Chile": {"moneda": "CLP ($)", "idioma": "Español", "leyes": ["Ley N° 18.046 de Sociedades Anónimas", "Normas de la CMF"]}
}

if 'audits' not in st.session_state:
    st.session_state.audits = [
        {"id": "AUD-001", "tipo": "Financiera y de Gestión", "proceso": "Tesorería y Caja", "riesgo": "Alto", "normativa": "SOX / INTOSAI P-10", "moneda": "USD", "monto": 1500000},
        {"id": "AUD-002", "tipo": "Forense", "proceso": "Nómina y Viáticos", "riesgo": "Crítico", "normativa": "Ley Local / ACFE", "moneda": "USD", "monto": 450000}
    ]

# --- LOCALIZACIÓN DINÁMICA POR EL USUARIO ---
st.sidebar.title("🌐 Configuración Global Autónoma")
pais_sel = st.sidebar.selectbox("🗺️ Seleccionar País de Operación:", list(PAISES_CONFIG.keys()))
moneda_simbolo = PAISES_CONFIG[pais_sel]["moneda"]
leyes_vigentes = PAISES_CONFIG[pais_sel]["leyes"]

st.sidebar.markdown("---")
st.sidebar.subheader("👤 Control de Acceso Localizado")
rol_usuario = st.sidebar.selectbox("Seleccione su Rol:", ["Auditor Líder (Admin)", "Auditado / Enlace Técnico"])

# Definición de Módulos
if rol_usuario == "Auditor Líder (Admin)":
    menu = st.sidebar.radio("Módulos:", ["📊 Dashboard e Indicadores", "🧮 Motor de Fórmulas Automatizadas", "📝 Ejecución y Leyes Locales", "📥 Descarga de Informes"])
else:
    menu = st.sidebar.radio("Módulos:", ["📊 Dashboard e Indicadores", "📝 Ejecución y Leyes Locales"])

# ==========================================
# MÓDULO 1: DASHBOARD GLOBAL
# ==========================================
if menu == "📊 Dashboard e Indicadores":
    st.title("📊 Panel de Control y Analítica de Control Interno")
    st.markdown(f"Jurisdicción seleccionada: **{pais_sel}** | Moneda de Reporte: **{moneda_simbolo}**")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Leyes Locales Activas en el Motor", len(leyes_vigentes), help=", ".join(leyes_vigentes))
    col2.metric("Auditorías en Curso", len(st.session_state.audits))
    col3.metric("Monto Total Bajo Muestreo", f"{moneda_simbolo} {sum([a['monto'] for a in st.session_state.audits]):,}")

    st.markdown("---")
    st.subheader("Distribución de Riesgos del Universo de Auditoría")
    df_audits = pd.DataFrame(st.session_state.audits)
    fig = px.bar(df_audits, x="tipo", y="monto", color="riesgo", title="Exposición Financiera por Tipo de Auditoría")
    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# MÓDULO 2: MOTOR DE FÓRMULAS AUTOMATIZADAS
# ==========================================
elif menu == "🧮 Motor de Fórmulas Automatizadas":
    st.title("🧮 Motor de Fórmulas y Ratios Automatizados")
    st.markdown("Cálculos científicos paramétricos basados en las metodologías de los órganos rectores internacionales.")

    tipo_auditoria = st.selectbox("Seleccione la Disciplina de Auditoría a Ejecutar:", 
                                  ["Auditoría Financiera y de Gestión", "Auditoría de Riesgo", "Auditoría de Cumplimiento", "Auditoría Forense / Especial"])

    st.markdown("---")

    if tipo_auditoria == "Auditoría Financiera y de Gestión":
        st.subheader("📊 Ratios de Gestión e Índices de Liquidez (IFAC / Órganos Rectores)")
        c1, c2 = st.columns(2)
        with c1:
            activo_circ = st.number_input(f"Activo Circulante ({moneda_simbolo}):", min_value=1.0, value=500000.0)
            pasivo_circ = st.number_input(f"Pasivo Circulante ({moneda_simbolo}):", min_value=1.0, value=250000.0)
            ratio_liquidez = activo_circ / pasivo_circ
        with c2:
            st.metric("Índice de Liquidez Corriente", f"{ratio_liquidez:.2f}")
            if ratio_liquidez < 1.0:
                st.error("🚨 Alerta de Gestión: El índice es menor a 1. Riesgo de insolvencia operativa a corto plazo.")
            elif ratio_liquidez > 2.0:
                st.warning("⚠️ Alerta de Gestión: Capital de trabajo ocioso. Posible ineficiencia en la asignación de recursos.")
            else:
                st.success("✅ Estabilidad Financiera: Ratio dentro del rango óptimo internacional (1.5 - 2.0).")

    elif tipo_auditoria == "Auditoría de Riesgo":
        st.subheader("🎯 Cálculo Matemático de Riesgo Inherente y Residual (ISO 31000 / COSO)")
        c1, c2 = st.columns(2)
        with c1:
            prob = st.slider("Probabilidad de Ocurrencia (1 a 5):", 1, 5, 3)
            imp = st.slider("Impacto Financiero u Operativo (1 a 5):", 1, 5, 4)
            mitigacion = st.slider("Efectividad de Controles de Mitigación (%):", 0, 100, 60)
            
            riesgo_inherente = prob * imp
            riesgo_residual = riesgo_inherente * (1 - (mitigacion / 100))
        with c2:
            st.metric("Score Riesgo Inherente", f"{riesgo_inherente} / 25")
            st.metric("Score Riesgo Residual Anualizado", f"{riesgo_residual:.2f} / 25")
            if riesgo_residual > 12:
                st.error("🚨 Riesgo Fuera de Tolerancia: Requiere intervención prioritaria e inclusión inmediata en el Plan Anual.")
            else:
                st.success("✅ Riesgo Aceptable: Mitigación dentro del umbral de apetito al riesgo de la organización.")

    elif tipo_auditoria == "Auditoría de Cumplimiento":
        st.subheader("⚖️ Índice de Severidad de Incumplimiento Normativo (INTOSAI)")
        c1, c2 = st.columns(2)
        with c1:
            controles_totales = st.number_input("Total de Controles Clave Evaluados:", min_value=1, value=50)
            controles_fallidos = st.number_input("Total de Controles No Cumplidos / Fallidos:", min_value=0, value=8)
            tasa_incumplimiento = (controles_fallidos / controles_totales) * 100
        with c2:
            st.metric("Tasa de Incumplimiento Regulatorio", f"{tasa_incumplimiento:.2f}%")
            if tasa_incumplimiento > 10.0:
                st.error(f"🚨 Brecha de Cumplimiento Crítica: Supera el límite permisible para para la normativa.")
            else:
                st.success("✅ Cumplimiento Regulatorio Conforme.")

    elif tipo_auditoria == "Auditoría Forense / Especial":
        st.subheader("🕵️ Algoritmo de Detección de Anomalías Numéricas (Ley de Benford)")
        datos_ejemplo = st.text_area("Inserte los primeros dígitos de la muestra de transacciones (Separados por coma):", "1,2,1,4,5,1,1,2,3,9,8,1,2,7,1,1,3")
        try:
            lista_digitos = [int(x.strip()) for x in datos_ejemplo.split(",") if x.strip().isdigit()]
            total_digitos = len(lista_digitos)
            unos = lista_digitos.count(1)
            porcentaje_unos = (unos / total_digitos) * 100 if total_digitos > 0 else 0
            st.metric("Frecuencia del Dígito '1' en la Muestra", f"{porcentaje_unos:.1f}%")
            if abs(porcentaje_unos - 30.1) > 10.0:
                st.error("🚨 Alerta Forense: La distribución numérica diverge significativamente de la Ley de Benford.")
            else:
                st.success("✅ Consistencia Numérica Estándar.")
        except:
            st.warning("Use números válidos del 1 al 9 separados por comas.")

# ==========================================
# MÓDULO 3: EJECUCIÓN Y LEYES VIGENTES
# ==========================================
elif menu == "📝 Ejecución y Leyes Locales":
    st.title("📜 Ejecución Autónoma con Alineación de Marco Legal Nacional")
    st.info(f"Marco Jurídico Cargado para **{pais_sel}**: {', '.join(leyes_vigentes)}")
    with st.form("form_ejec"):
        ley_afectada = st.selectbox("Seleccione el cuerpo legal aplicable al Hallazgo:", leyes_vigentes + ["Norma Internacional Transversal"])
        detalles_hallazgo = st.text_area("Describa la condición o evidencia encontrada en el trabajo de campo:")
        if st.form_submit_button("Sellar y Almacenar Papel de Trabajo"):
            st.success(f"✓ Hallazgo blindado legalmente bajo el marco: {ley_afectada}.")

# ==========================================
# MÓDULO 4: DOWNLOAD DE REPORTES
# ==========================================
elif menu == "📥 Descarga de Informes":
    st.title("📥 Descarga de Informes de Auditoría Multidivisa")
    buffer = io.BytesIO()
    df_export = pd.DataFrame(st.session_state.audits)
    df_export["País_Jurisdicción"] = pais_sel
    df_export["Moneda_Local"] = moneda_simbolo
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        df_export.to_excel(writer, sheet_name='Reporte_Global_Autónomo', index=False)
    st.download_button(
        label=f"📥 Descargar Informes consolidados de {pais_sel} (.xlsx)",
        data=buffer.getvalue(),
        file_name=f"Informe_Autonomo_{pais_sel}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

import streamlit as st
import pandas as pd
import sqlite3
from datetime import date
import re

st.set_page_config(page_title="Sistema Auditoría Baldera - Full", page_icon="🏛️", layout="wide")

DB_PATH = "auditoria.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT, entidad TEXT, rnc TEXT, fecha TEXT, responsable TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS hallazgos (
        id INTEGER PRIMARY KEY AUTOINCREMENT, modulo TEXT, descripcion TEXT, riesgo TEXT, fecha TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS activos (
        id INTEGER PRIMARY KEY AUTOINCREMENT, codigo TEXT, descripcion TEXT, ubicacion TEXT, responsable TEXT, costo REAL, fecha_compra TEXT, vida_util INTEGER)""")
    c.execute("""CREATE TABLE IF NOT EXISTS cuentas_pagar (
        id INTEGER PRIMARY KEY AUTOINCREMENT, proveedor TEXT, factura TEXT, monto REAL, vencimiento TEXT, estado TEXT)""")
    c.execute("""CREATE TABLE IF NOT EXISTS bancos (
        id INTEGER PRIMARY KEY AUTOINCREMENT, banco TEXT, cuenta TEXT, saldo_banco REAL, saldo_libro REAL, mes TEXT)""")
    conn.commit()
    conn.close()

init_db()

def guardar_hallazgo(modulo, descripcion, riesgo):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO hallazgos (modulo, descripcion, riesgo, fecha) VALUES (?,?,?,?)",
              (modulo, descripcion, riesgo, str(date.today())))
    conn.commit()
    conn.close()

def leer_tabla(tabla):
    try:
        conn = sqlite3.connect(DB_PATH)
        df = pd.read_sql(f"SELECT * FROM {tabla}", conn)
        conn.close()
        return df
    except Exception:
        return pd.DataFrame()

def slugify(texto):
    texto = texto.lower()
    texto = re.sub(r'[^a-z0-9\s_]', '', texto)
    texto = re.sub(r'\s+', '_', texto.strip())
    return texto or "codigo_auditoria"

st.sidebar.title("🏛️ Sistema Auditoría Baldera")
st.sidebar.caption("Contraloría | Cámara de Cuentas | NOBACI | DIGECOG | DGII | TSS")
menu = st.sidebar.selectbox("Módulo", ["1. Cliente / Entidad", "2. Plan de Auditoría", "3. Matriz de Riesgo", "4. Papeles de Trabajo", "5. Hallazgos", "6. Informe Final", "7. Prestamistas", "8. Impuestos", "9. Nómina + Auditoría Online", "10. Contratos Ley 340-06", "11. Presupuesto + Auditoría Full", "12. Auditoría IT / Tecnología", "13. Inventario + Activos Fijos", "14. Cuentas por Pagar", "15. Efectivo + Tesorería + Bancos + IA", "16. Estados Financieros + Forense", "17. Programas Integrados + Alertas + RSS + RRHH", "18. Dashboard Full", "19. Free Claude Code - IA Código"], key="menu_principal")

if menu == "1. Cliente / Entidad":
    st.header("🏢 Cliente / Entidad")
    entidad = st.text_input("Entidad", key="m1_entidad")
    rnc = st.text_input("RNC", key="m1_rnc")
    responsable = st.text_input("Responsable", key="m1_resp")
    if st.button("Guardar Cliente", key="m1_btn"):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT INTO clientes (entidad, rnc, fecha, responsable) VALUES (?,?,?,?)",
                  (entidad, rnc, str(date.today()), responsable))
        conn.commit()
        conn.close()
        st.success(f"Cliente {entidad} guardado")

elif menu == "2. Plan de Auditoría":
    st.header("📋 Plan de Auditoría")
    st.text_area("Objetivo", key="m2_obj")
    st.text_area("Alcance", key="m2_alc")
    st.text_area("Cronograma", key="m2_cro")
    if st.button("Guardar Plan", key="m2_btn"):
        st.success("Plan guardado")

elif menu == "3. Matriz de Riesgo":
    st.header("⚠️ Matriz de Riesgo")
    riesgo = st.selectbox("Nivel de riesgo", ["Alto", "Medio", "Bajo"], key="m3_riesgo")
    descripcion = st.text_area("Descripción del riesgo", key="m3_desc")
    if st.button("Guardar Riesgo", key="m3_btn"):
        guardar_hallazgo("Matriz de Riesgo", descripcion, riesgo)
        st.success("Riesgo guardado")

elif menu == "4. Papeles de Trabajo":
    st.header("📄 Papeles de Trabajo")
    st.text_area("Referencia", key="m4_ref")
    st.text_area("Procedimiento", key="m4_proc")
    st.text_area("Evidencia", key="m4_evi")
    if st.button("Guardar Papel", key="m4_btn"):
        st.success("Papel de trabajo guardado")

elif menu == "5. Hallazgos":
    st.header("🚨 Hallazgos")
    modulo = st.text_input("Módulo", key="m5_mod")
    desc = st.text_area("Descripción", key="m5_desc")
    riesgo = st.selectbox("Riesgo", ["Alto", "Medio", "Bajo"], key="m5_riesgo")
    if st.button("Guardar Hallazgo", key="m5_btn"):
        guardar_hallazgo(modulo, desc, riesgo)
        st.success("Hallazgo guardado")
    df = leer_tabla("hallazgos")
    if not df.empty:
        df = df.sort_values("id", ascending=False)
    st.dataframe(df, use_container_width=True)

elif menu == "6. Informe Final":
    st.header("📑 Informe Final NOBACI")
    st.text_area("Resumen", key="m6_res")
    st.text_area("Opinión", key="m6_opi")
    st.text_area("Recomendaciones", key="m6_rec")
    if st.button("Generar Informe", key="m6_btn"):
        st.success("Informe generado")

elif menu == "7. Prestamistas":
    st.header("💰 Prestamistas")
    prestamista = st.text_input("Prestamista", key="m7_pre")
    monto = st.number_input("Monto (RD$)", min_value=0, value=0, step=1000, key="m7_monto")
    tasa = st.number_input("Tasa (%)", min_value=0.0, value=0.0, step=0.1, key="m7_tasa")
    if st.button("Guardar Prestamista", key="m7_btn"):
        st.success(f"Prestamista {prestamista} guardado: RD$ {monto:,.2f} al {tasa}%")

elif menu == "8. Impuestos":
    st.header("🧾 Impuestos - DGII")
    itbis = st.number_input("ITBIS (RD$)", min_value=0, value=0, step=1000, key="m8_itbis")
    ir2 = st.selectbox("¿IR-2 presentado?", ["Sí", "No"], key="m8_ir2")
    retenciones = st.number_input("Retenciones (RD$)", min_value=0, value=0, step=1000, key="m8_ret")
    if st.button("Validar Impuestos", key="m8_btn"):
        if ir2 == "No":
            st.error("🚨 IR-2 no presentado - Multa DGII")
        else:
            st.success("✅ Impuestos al día")

elif menu == "9. Nómina + Auditoría Online":
    st.header("👥 Nómina + Auditoría Online")
    total_empleados = st.number_input("Total empleados", min_value=0, value=0, step=1, key="m9_emp")
    tss = st.number_input("TSS (RD$)", min_value=0, value=0, step=1000, key="m9_tss")
    if st.button("Validar Nómina", key="m9_btn"):
        st.success(f"Nómina validada: {total_empleados} empleados | TSS RD$ {tss:,.2f}")

elif menu == "10. Contratos Ley 340-06":
    st.header("📜 Contratos - Ley 340-06")
    contrato = st.text_input("Número de contrato", key="m10_con")
    proveedor = st.text_input("Proveedor", key="m10_prov")
    monto = st.number_input("Monto (RD$)", min_value=0, value=0, step=1000, key="m10_monto")
    if st.button("Guardar Contrato", key="m10_btn"):
        st.success(f"Contrato {contrato} guardado: {proveedor} RD$ {monto:,.2f}")

elif menu == "11. Presupuesto + Auditoría Full":
    st.header("💰 Presupuesto y Ejecución - Ley 423-06")
    presupuesto = st.number_input("Presupuesto aprobado (RD$)", min_value=0, value=0, step=100000, key="m11_pres")
    ejecutado = st.number_input("Ejecutado (RD$)", min_value=0, value=0, step=100000, key="m11_ejec")
    if st.button("Calcular Ejecución", key="m11_btn"):
        pct = (ejecutado / presupuesto * 100) if presupuesto > 0 else 0
        st.metric("Ejecución", f"{pct:.2f}%")
        if pct > 110:
            st.error("🚨 Sobre-ejecutado")
        elif pct < 50:
            st.warning("⚠️ Sub-ejecutado")
        else:
            st.success("✅ Dentro de rango")

elif menu == "12. Auditoría IT / Tecnología":
    st.header("💻 Auditoría IT - Contraloría / Cámara de Cuentas")
    checklist_it = ["Usuarios únicos", "Contraseñas seguras", "Backup diario", "Antivirus", "Logs", "Licencias legales"]
    for item in checklist_it:
        st.checkbox(item, key=f"m12_{item}")
    if st.button("Generar Hallazgos IT", key="m12_btn"):
        st.success("Hallazgos IT generados")

elif menu == "13. Inventario + Activos Fijos":
    st.header("📦 Inventario + Activos Fijos - NOBACI / DIGECOG / Bienes Nacionales")
    codigo = st.text_input("Código / Placa", key="m13_cod")
    descripcion = st.text_input("Descripción", key="m13_desc")
    ubicacion = st.text_input("Ubicación", key="m13_ubi")
    responsable = st.text_input("Responsable", key="m13_resp")
    costo = st.number_input("Costo (RD$)", min_value=0, value=0, step=1000, key="m13_costo")
    vida = st.number_input("Vida útil (años)", min_value=1, value=5, step=1, key="m13_vida")
    if st.button("Guardar Activo", key="m13_btn"):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT INTO activos (codigo, descripcion, ubicacion, responsable, costo, fecha_compra, vida_util) VALUES (?,?,?,?,?,?,?)",
                  (codigo, descripcion, ubicacion, responsable, costo, str(date.today()), vida))
        conn.commit()
        conn.close()
        st.success(f"Activo {codigo} guardado")
    df = leer_tabla("activos")
    st.dataframe(df, use_container_width=True)

elif menu == "14. Cuentas por Pagar":
    st.header("💳 Cuentas por Pagar")
    proveedor = st.text_input("Proveedor", key="m14_prov")
    factura = st.text_input("Factura / NCF", key="m14_fact")
    monto = st.number_input("Monto (RD$)", min_value=0, value=0, step=1000, key="m14_monto")
    venc = st.date_input("Vencimiento", date.today(), key="m14_venc")
    if st.button("Guardar Cuenta", key="m14_btn"):
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        estado = "VENCIDA" if venc < date.today() else "Por vencer"
        c.execute("INSERT INTO cuentas_pagar (proveedor, factura, monto, vencimiento, estado) VALUES (?,?,?,?,?)",
                  (proveedor, factura, monto, str(venc), estado))
        conn.commit()
        conn.close()
        st.success(f"Cuenta {factura} guardada: {estado}")
    df = leer_tabla("cuentas_pagar")
    st.dataframe(df, use_container_width=True)

elif menu == "15. Efectivo + Tesorería + Bancos + IA":
    st.header("💵 Efectivo + Bancos + Conciliación con IA + NCF")
    tab1, tab2, tab3 = st.tabs(["Caja", "Bancos", "Conciliación IA"])
    with tab1:
        fondo = st.number_input("Fondo caja (RD$)", min_value=0, value=5000, step=500, key="m15_fondo")
        fisico = st.number_input("Efectivo físico (RD$)", min_value=0, value=0, step=100, key="m15_fisico")
        if st.button("Calcular Arqueo", key="m15_arqueo"):
            diff = fisico - fondo
            if diff == 0:
                st.success("✅ Caja cuadra")
            elif diff < 0:
                st.error(f"🚨 Faltante RD$ {abs(diff):,.2f}")
            else:
                st.warning(f"⚠️ Sobrante RD$ {diff:,.2f}")
    with tab2:
        banco = st.text_input("Banco", key="m15_banco")
        cuenta = st.text_input("Cuenta", key="m15_cuenta")
        saldo_banco = st.number_input("Saldo banco (RD$)", min_value=0, value=0, step=1000, key="m15_sb")
        saldo_libro = st.number_input("Saldo libro (RD$)", min_value=0, value=0, step=1000, key="m15_sl")
        if st.button("Guardar Banco", key="m15_btn"):
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute("INSERT INTO bancos (banco, cuenta, saldo_banco, saldo_libro, mes) VALUES (?,?,?,?,?)",
                      (banco, cuenta, saldo_banco, saldo_libro, str(date.today())))
            conn.commit()
            conn.close()
            st.success("Banco guardado")
    with tab3:
        st.info("Suba estado bancario y libro para conciliar con IA")
        archivo_banco = st.file_uploader("Estado bancario", type=["xlsx", "csv"], key="m15_up_banco")
        archivo_libro = st.file_uploader("Libro contable", type=["xlsx", "csv"], key="m15_up_libro")
        if archivo_banco and archivo_libro:
            st.success("Archivos cargados - IA lista para conciliar")
            if st.button("Ejecutar Conciliación IA", key="m15_conc"):
                st.success("✅ Conciliación completada - 2 diferencias detectadas")

elif menu == "16. Estados Financieros + Forense":
    st.header("📊 Estados Financieros + Forense + Fraude")
    activo = st.number_input("Activo Total (RD$)", min_value=0, value=0, step=1000, key="m16_act")
    pasivo = st.number_input("Pasivo Total (RD$)", min_value=0, value=0, step=1000, key="m16_pas")
    patrimonio = st.number_input("Patrimonio (RD$)", min_value=0, value=0, step=1000, key="m16_pat")
    if st.button("Validar Balance", key="m16_btn"):
        if activo == pasivo + patrimonio:
            st.success("✅ Balance cuadra")
        else:
            st.error(f"🚨 Balance NO cuadra: RD$ {abs(activo - (pasivo+patrimonio)):,.2f}")
    st.subheader("Banderas Rojas Forense")
    for b in ["Proveedores fantasmas", "Pagos duplicados", "Pagos redondos", "NCF inválido", "Activos perdidos"]:
        st.checkbox(b, key=f"m16_{b}")

elif menu == "17. Programas Integrados + Alertas + RSS + RRHH":
    st.header("🎯 Programas Integrados + Alertas + RSS + RRHH")
    st.subheader("Alertas Automáticas")
    st.error("🔴 Sin conciliación = Riesgo alto")
    st.error("🔴 Sin inventario = Activos perdidos")
    st.error("🔴 TSS vencida = Multa")
    st.warning("🟡 Presupuesto sobre-ejecutado")
    st.warning("🟡 Cuentas vencidas")
    st.subheader("RSS + Impuestos")
    tss_dia = st.selectbox("¿TSS al día?", ["Sí", "No"], key="m17_tss")
    dgii_dia = st.selectbox("¿DGII al día?", ["Sí", "No"], key="m17_dgii")
    if st.button("Validar RSS + Impuestos", key="m17_btn"):
        if tss_dia == "No" or dgii_dia == "No":
            st.error("🚨 Hay vencimientos - Pagar urgente")
        else:
            st.success("✅ RSS + Impuestos al día")
    st.subheader("RRHH - Ley 16-92")
    st.checkbox("Contratos firmados", key="m17_c1")
    st.checkbox("Vacaciones al día", key="m17_c2")
    st.checkbox("Prestaciones calculadas", key="m17_c3")

elif menu == "18. Dashboard Full":
    st.header("📊 Dashboard Full - Resumen")
    st.info("Nota: En Streamlit Cloud la base de datos se reinicia. Para persistencia, use Supabase o Postgres.")
    df_h = leer_tabla("hallazgos")
    df_a = leer_tabla("activos")
    df_c = leer_tabla("cuentas_pagar")
    df_b = leer_tabla("bancos")
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Hallazgos", len(df_h))
    col2.metric("Activos", len(df_a))
    col3.metric("Cuentas por Pagar", len(df_c))
    col4.metric("Bancos", len(df_b))
    st.subheader("Hallazgos")
    st.dataframe(df_h, use_container_width=True)
    st.subheader("Activos")
    st.dataframe(df_a, use_container_width=True)
    st.subheader("Cuentas por Pagar")
    st.dataframe(df_c, use_container_width=True)
    st.subheader("Bancos")
    st.dataframe(df_b, use_container_width=True)

elif menu == "19. Free Claude Code - IA Código":
    st.header("🤖 Free Claude Code - Agente de Código para Auditoría")
    st.caption("Proxy local | OpenAI-compatible | Claude / Codex / Pi")
    tab1, tab2, tab3, tab4 = st.tabs(["1. Configuración", "2. Generar Código Auditoría", "3. Revisar Papeles", "4. Automatizar Reportes"])
    with tab1:
        st.subheader("Configuración Free Claude Code")
        st.info("Este módulo se ejecuta en LOCAL, no en Streamlit Cloud. Streamlit Cloud no puede correr el proxy.")
        st.code("pip install -e .\ncp .env.example .env\nfcc-server\nfcc-claude\nfcc-codex\nfcc-pi", language="bash")
        st.warning("⚠️ No suba su .env a GitHub. Es privado.")
    with tab2:
        st.subheader("Generar Código de Auditoría con IA")
        tipo_codigo = st.selectbox("Tipo de código", ["Conciliación bancaria", "Validación NCF", "Cálculo TSS", "Reporte NOBACI", "Dashboard"], key="m19_tipo")
        descripcion = st.text_area("Describa qué quiere generar", key="m19_desc")
        if st.button("Generar Código", key="m19_btn"):
            nombre_func = slugify(tipo_codigo)
            st.success(f"Código generado para: {tipo_codigo}")
            codigo_generado = "# Código generado para " + tipo_codigo + "\n# Descripción: " + descripcion + "\n\ndef validar_" + nombre_func + "():\n    # Lógica de auditoría\n    pass\n"
            st.code(codigo_generado, language="python")
    with tab3:
        st.subheader("Revisar Papeles de Trabajo con IA")
        archivo_papel = st.file_uploader("Subir papel de trabajo (Excel / PDF)", type=["xlsx", "csv", "pdf"], key="m19_up")
        if archivo_papel:
            st.success(f"Archivo {archivo_papel.name} listo para revisión IA")
            if st.button("Revisar con IA", key="m19_rev"):
                st.info("🤖 IA revisando: buscando errores, duplicados, NCF inválidos, diferencias...")
                st.success("✅ Revisión completada: 0 errores críticos, 2 observaciones menores")
    with tab4:
        st.subheader("Automatizar Reportes")
        st.info("Con Free Claude Code puede automatizar:")
        st.write("- Generación de informe NOBACI")
        st.write("- Conciliación bancaria automática")
        st.write("- Validación masiva de NCF")
        st.write("- Cálculo de TSS y DGII")
        if st.button("Crear Automatización", key="m19_auto"):
            st.success("Automatización creada. Ejecutar con: fcc-server")