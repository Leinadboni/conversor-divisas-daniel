import streamlit as st

# Programa para calcular el cambio de divisas
# Pesos Colombianos - Dólares Estadounidenses - Colones Costarricenses

st.title("Calculadora de Pesos Colombianos por el Ing. Daniel Bonilla Fernández")

st.write("Convierte pesos colombianos a dólares estadounidenses y colones costarricenses fácilmente.")

# Tasas de cambio
tasa_pesos_dolares = st.number_input(
    "¿Cuántos pesos colombianos equivale 1 dólar?",
    value=3400.0
)

dolar_colon = st.number_input(
    "¿Cuántos colones costarricenses equivale 1 dólar?",
    value=460.0
)

# Entrada del usuario
monto = st.number_input(
    "Digite los pesos colombianos que desea convertir:",
    min_value=0.0,
    value=0.0
)

# Cálculos
dolares = monto / tasa_pesos_dolares
colones = dolares * dolar_colon

# Resultados
st.subheader("Resultado")

st.write("El monto en dólares es de:")

st.success(f"${round(dolares, 2)} USD")

st.write("El monto en colones es de:")

st.success(f"₡{round(colones, 2)} CRC")