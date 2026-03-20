# ==============================
# app.py - Simulación M/M/1
# ==============================

import streamlit as st
import math

st.set_page_config(page_title="Simulación M/M/1", layout="centered")

st.title("📊 Simulación de Sistema de Colas M/M/1")
st.markdown("Aplicación para analizar el desempeño de un sistema de colas con un solo servidor.")

# ==============================
# INPUTS
# ==============================

st.sidebar.header("Parámetros del sistema")

lambda_rate = st.sidebar.number_input("Tasa de llegada (λ) [solicitudes/hora]", min_value=0.1, value=18.0)
mu_rate = st.sidebar.number_input("Tasa de servicio (μ) [solicitudes/hora]", min_value=0.1, value=24.0)

# ==============================
# VALIDACIÓN
# ==============================

if lambda_rate >= mu_rate:
    st.error("⚠ El sistema NO es estable (λ debe ser menor que μ)")
else:
    # ==============================
    # CÁLCULOS
    # ==============================

    rho = lambda_rate / mu_rate
    P0 = 1 - rho
    Lq = (rho**2) / (1 - rho)
    L = rho / (1 - rho)
    Wq = Lq / lambda_rate
    W = L / lambda_rate
    P_n_ge_4 = rho**4

    # ==============================
    # RESULTADOS
    # ==============================

    st.header("📈 Resultados del sistema")

    st.metric("Utilización (ρ)", f"{rho:.4f}")
    st.metric("Probabilidad sistema vacío (P0)", f"{P0:.4f}")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Lq (cola)", f"{Lq:.4f}")
        st.metric("Wq (horas)", f"{Wq:.4f}")
        st.metric("Wq (minutos)", f"{Wq*60:.2f}")

    with col2:
        st.metric("L (sistema)", f"{L:.4f}")
        st.metric("W (horas)", f"{W:.4f}")
        st.metric("W (minutos)", f"{W*60:.2f}")

    st.metric("Probabilidad N ≥ 4", f"{P_n_ge_4:.4f}")

    # ==============================
    # INTERPRETACIÓN
    # ==============================

    st.header("🧠 Interpretación")

    if rho < 0.5:
        estado = "Sistema holgado (baja utilización)"
    elif rho < 0.8:
        estado = "Sistema en zona moderada (controlado pero exigido)"
    else:
        estado = "Sistema en zona peligrosa (alta congestión)"

    st.write(f"**Estado del sistema:** {estado}")

    st.write("""
    - A mayor utilización (ρ), mayor congestión.
    - Los tiempos de espera crecen de forma no lineal.
    - Probabilidades altas de muchos clientes indican saturación.
    """)

    # ==============================
    # CONCLUSIÓN
    # ==============================

    st.header("📌 Conclusión")

    if rho >= 0.8:
        st.error("El sistema está en zona crítica. Se recomienda aumentar capacidad.")
    elif rho >= 0.7:
        st.warning("El sistema está exigido. Monitorear y considerar mejoras.")
    else:
        st.success("El sistema opera en condiciones saludables.")

# ==============================
# FOOTER
# ==============================

st.markdown("---")
st.markdown("Desarrollado para Simulación de Sistemas | M/M/1")
