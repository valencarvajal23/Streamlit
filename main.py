import streamlit as st

# Configuración de la página principal
st.set_page_config(
    page_title="Spa de Uñas",
    page_icon="💅🏻",
    layout="centered",
)

st.title("💅🏻 Bienvenidos al Spa de Uñas")
st.image(
    "images/spa.png",
    caption="Un espacio diseñado para tu cuidado y estilo"
)
st.write(
    """
    En nuestro Spa de Uñas, encontrarás un ambiente relajante y moderno
    pensado para consentirte.  
    Aquí podrás disfrutar de servicios de manicure, pedicure
    y diseños personalizados en un espacio lleno de estilo y color rosado.
    """
)
