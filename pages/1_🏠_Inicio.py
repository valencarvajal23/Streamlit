import streamlit as st

st.title("🩷 Inicio")
st.subheader("Sobre nuestro Spa")

st.write(
    """
    Somos un spa especializado en el cuidado de uñas y la belleza de manos y pies.  
    Nuestro equipo ofrece atención personalizada para que cada visita sea
    una experiencia única. 
    """
)

st.image(
    "https://cdn1.treatwell.net/images/view/v2.i7379851.w720.h480.x5F15B4CB/",
    caption="Relájate mientras cuidamos de ti"
)

# --- Submenú con pestañas ---
st.markdown("### 📖 Conócenos")
tab1, tab2, tab3, tab4 = st.tabs(["🌟 Visión", "🎯 Misión", "💎 Valores", "💅 Servicios"])

with tab1:
    st.write(
        """
        Ser el spa de uñas más reconocido en la ciudad por nuestra innovación,  
        excelencia en el servicio y por ofrecer experiencias únicas de relajación y estilo.
        """
    )

with tab2:
    st.write(
        """
        Brindar bienestar y belleza a través del cuidado de uñas, manos y pies,  
        con un equipo profesional, productos de calidad y un ambiente relajante en tonos rosados.
        """
    )

with tab3:
    st.write(
        """
        🌸 Compromiso  
        🌸 Calidad  
        🌸 Innovación  
        🌸 Confianza  
        🌸 Respeto por nuestros clientes
        """
    )

with tab4:
    st.write(
        """
        - Manicure clásico y en gel  
        - Pedicure spa con hidratación  
        - Diseños personalizados y artísticos  
        - Tratamientos de relajación para manos y pies  
        """
    )

# --- Menú de servicios con imágenes ---
st.markdown("### 💅🏻 Nuestros servicios")
menu = st.radio("Elige una sección:", ["Manicure", "Pedicure", "Decoración"])

if menu == "Manicure":
    st.write("Ofrecemos manicures clásicos, en gel y spa con hidratación.")
    st.image(
        "https://previews.123rf.com/images/mariiaboiko/mariiaboiko1802/mariiaboiko180200238/95597627-beautiful-purple-manicure-with-spa-essentials-on-wooden-background.jpg",
        caption="Manicure elegante y delicado"
    )

elif menu == "Pedicure":
    st.write("Nuestros pedicures combinan limpieza, hidratación y estilo.")
    st.image(
        "https://previews.123rf.com/images/freebird2000/freebird20001708/freebird2000170800263/84875141-spa-treatment-and-product-for-female-feet-and-manicure-nails-spa-with-pink-flower-copy-space-soft.jpg",
        caption="Cuidado profesional de pies"
    )

else:
    st.write("Encuentra diseños modernos y personalizados para tus uñas.")
    st.image(
        "https://i.pinimg.com/736x/72/1d/7e/721d7e4524d499b181972fe3a44ec760.jpg",
        caption="Decoraciones únicas para tu estilo"
    )
