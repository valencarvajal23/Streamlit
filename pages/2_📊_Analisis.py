import streamlit as st
import pandas as pd

st.title("📊 Análisis de Servicios")

data = {
    "Servicio": ["Manicure", "Pedicure", "Decoración", "Spa completo"],
    "Clientes": [120, 90, 70, 50],
    "Satisfacción (%)": [95, 92, 90, 97]
}
df = pd.DataFrame(data)

st.write("Aquí puedes ver un pequeño análisis de los servicios más solicitados en el Spa de Uñas:")
st.dataframe(df)

# Gráfico de barras
st.subheader("📌 Número de clientes por servicio")
st.bar_chart(df.set_index("Servicio")["Clientes"])

# Gráfico de línea
st.subheader("📌 Nivel de satisfacción por servicio")
st.line_chart(df.set_index("Servicio")["Satisfacción (%)"])

# Gráfico circular (usamos plotly para más estilo)
import plotly.express as px
fig = px.pie(df, values="Clientes", names="Servicio", title="Distribución de clientes")
st.plotly_chart(fig)

st.write(
    """
    👉 Como se observa:  
    - El **Manicure** es el servicio más solicitado.  
    - El **Spa completo** es el de mayor satisfacción, aunque con menos clientes.  
    - La **Decoración** sigue creciendo gracias a la demanda de diseños personalizados.  
    """
)
