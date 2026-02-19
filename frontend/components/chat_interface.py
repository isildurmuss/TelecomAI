"""
Chat Arayüzü - Doğal dil ile müşteri sorgulama
"""
import streamlit as st


def render_chat(chat_fn, render_results_fn):
    """Chatbot arayüzü"""

    st.subheader("💬 AI Asistan ile Konusun")
    st.caption("Fiber internet veya baz istasyonu erisimi hakkinda sorularinizi dogal dilde yazin.")

    # Sohbet geçmişi
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Merhaba! 👋 Ben TelekomAI asistaniyim. "
                           "Fiber internet veya baz istasyonu erisimi hakkinda "
                           "sorularinizi yanıtlayabilirim.\n\n"
                           "Ornek sorular:\n"
                           "- *Aydin Efeler'e fiber gelir mi?*\n"
                           "- *Nazilli'deki en yakin baz istasyonu nerede?*\n"
                           "- *Kusadasi merkezde internet altyapisi nasil?*"
            }
        ]

    # Mesajları göster
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            # Analiz sonucu varsa göster
            if message.get("analysis_data"):
                render_results_fn(message["analysis_data"])

    # Kullanıcı girişi
    if prompt := st.chat_input("Sorunuzu yazin..."):
        # Kullanıcı mesajını ekle
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # AI yanıtı
        with st.chat_message("assistant"):
            with st.spinner("Dusunuyorum..."):
                result = chat_fn(prompt)

                if result:
                    st.markdown(result["reply"])

                    msg = {"role": "assistant", "content": result["reply"]}

                    # Analiz sonucu varsa göster
                    if result.get("has_analysis") and result.get("analysis"):
                        msg["analysis_data"] = result["analysis"]
                        render_results_fn(result["analysis"])

                    st.session_state.messages.append(msg)
                else:
                    error_msg = "Uzgunum, bir sorun olustu. Lutfen tekrar deneyin."
                    st.markdown(error_msg)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": error_msg}
                    )
