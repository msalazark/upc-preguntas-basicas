import streamlit as st
import random
import time

# -----------------------------
# 1. Banco de enunciados
# -----------------------------
statements = [
    # --- Descriptiva ---
    ("El informe indica que 45% de los visitantes provienen de redes sociales.", "Descriptiva"),
    ("La tasa de rebote de la landing page fue de 60%.", "Descriptiva"),
    ("El dashboard muestra que se realizaron 3,500 transacciones en julio.", "Descriptiva"),
    ("El reporte muestra que la mayoría de usuarios se conecta desde Lima.", "Descriptiva"),
    ("El sistema registra que el 80% de clientes son recurrentes.", "Descriptiva"),
    ("En el último mes se sumaron 1,200 seguidores nuevos en Instagram.", "Descriptiva"),
    ("El tiempo promedio en la página fue de 3 minutos.", "Descriptiva"),
    ("El CTR de la campaña en Google Ads fue de 4.5%.", "Descriptiva"),
    ("La tienda recibió 500 devoluciones en la última semana.", "Descriptiva"),
    ("El funnel muestra que 2,000 personas añadieron al carrito.", "Descriptiva"),
    ("El análisis indica que se enviaron 10,000 correos en la campaña.", "Descriptiva"),
    ("Se observa que el canal con más visitas fue Facebook Ads.", "Descriptiva"),

    # --- Diagnóstica ---
    ("Los usuarios abandonan el carrito porque el costo de envío es alto.", "Diagnóstica"),
    ("La alta tasa de rebote se debe a la lentitud de la página.", "Diagnóstica"),
    ("El bajo CTR se explica por creatividades poco atractivas.", "Diagnóstica"),
    ("Los clientes prefieren retirar en tienda por los costos de delivery.", "Diagnóstica"),
    ("La mayoría de devoluciones están asociadas a problemas de talla.", "Diagnóstica"),
    ("El descenso en ventas coincide con la falta de stock en productos clave.", "Diagnóstica"),
    ("La caída en engagement se relaciona con horarios de publicación inadecuados.", "Diagnóstica"),
    ("El abandono en la app ocurre porque el proceso de pago es confuso.", "Diagnóstica"),
    ("Los leads no califican porque el formulario solicita demasiada información.", "Diagnóstica"),
    ("La baja conversión proviene de páginas con copy genérico.", "Diagnóstica"),
    ("El alto churn está asociado a precios más altos que la competencia.", "Diagnóstica"),
    ("El crecimiento en quejas se debe a un error en la última actualización.", "Diagnóstica"),

    # --- Predictiva ---
    ("Se estima que la campaña navideña generará un 20% más de ventas.", "Predictiva"),
    ("El modelo proyecta un crecimiento del 15% en visitas para el próximo mes.", "Predictiva"),
    ("Se espera que la tasa de conversión suba a 5% con la nueva estrategia.", "Predictiva"),
    ("El forecast indica que en Q4 se alcanzarán 10,000 clientes activos.", "Predictiva"),
    ("Las proyecciones muestran que los ingresos superarán el millón este año.", "Predictiva"),
    ("Se prevé que TikTok supere a Facebook como principal fuente de tráfico.", "Predictiva"),
    ("El churn proyectado es de 12% en el próximo trimestre.", "Predictiva"),
    ("El análisis predice que los viernes son los días con más ventas online.", "Predictiva"),
    ("Se espera que el ticket promedio aumente a 75 soles.", "Predictiva"),
    ("El modelo ARIMA estima un incremento constante en leads.", "Predictiva"),
    ("La predicción sugiere que las ventas caerán en enero tras la temporada.", "Predictiva"),
    ("El pronóstico indica que el próximo lanzamiento tendrá 8% de adopción inicial.", "Predictiva"),

    # --- Prescriptiva ---
    ("La plataforma recomienda enviar un cupón de 10% a quienes abandonan carrito.", "Prescriptiva"),
    ("El sistema sugiere invertir más en anuncios de video para captar atención.", "Prescriptiva"),
    ("Se aconseja optimizar el proceso de pago reduciendo pasos.", "Prescriptiva"),
    ("El modelo recomienda segmentar campañas por edad y ubicación.", "Prescriptiva"),
    ("El sistema propone automatizar los correos post-compra.", "Prescriptiva"),
    ("El análisis sugiere probar un descuento flash de 24 horas.", "Prescriptiva"),
    ("El algoritmo recomienda usar influencers micro en lugar de macro.", "Prescriptiva"),
    ("Se aconseja mejorar la velocidad de carga para retener usuarios.", "Prescriptiva"),
    ("El sistema propone activar campañas de remarketing.", "Prescriptiva"),
    ("La plataforma sugiere enviar recordatorios de carrito abandonado a las 24h.", "Prescriptiva"),
    ("El análisis recomienda ofrecer envíos gratis en compras mayores a 100 soles.", "Prescriptiva"),
    ("El algoritmo sugiere rotar creatividades cada 7 días.", "Prescriptiva"),
    ("El sistema aconseja asignar más presupuesto a campañas con ROAS alto.", "Prescriptiva"),
]

# -----------------------------
# 2. Configuración inicial
# -----------------------------
if "questions" not in st.session_state:
    st.session_state.questions = random.sample(statements, 5)  # 5 aleatorias
    st.session_state.current_q = 0
    st.session_state.score = 0
    st.session_state.start_time = time.time()

# -----------------------------
# 3. Mostrar preguntas
# -----------------------------
st.title("Quiz: Tipos de Analytics")
st.subheader("Clasifica cada enunciado en máximo 20 segundos ⏱")

if st.session_state.current_q < len(st.session_state.questions):
    question, answer = st.session_state.questions[st.session_state.current_q]

    elapsed = time.time() - st.session_state.start_time
    remaining = max(0, 20 - int(elapsed))

    st.write(f"**Pregunta {st.session_state.current_q+1}/5**")
    st.info(question)

    st.write(f"⏳ Tiempo restante: {remaining} segundos")

    if remaining == 0:
        st.warning("¡Tiempo agotado!")
        st.session_state.current_q += 1
        st.session_state.start_time = time.time()
    else:
        option = st.radio("Selecciona el tipo:", ["Descriptiva", "Diagnóstica", "Predictiva", "Prescriptiva"], key=st.session_state.current_q)
        if st.button("Responder"):
            if option == answer:
                st.success("✅ Correcto")
                st.session_state.score += 1
            else:
                st.error(f"❌ Incorrecto. Era: {answer}")
            st.session_state.current_q += 1
            st.session_state.start_time = time.time()
else:
    st.success(f"🎉 Has terminado el quiz. Tu puntaje: {st.session_state.score}/5")
    if st.button("Jugar de nuevo"):
        st.session_state.questions = random.sample(statements, 5)
        st.session_state.current_q = 0
        st.session_state.score = 0
        st.session_state.start_time = time.time()
