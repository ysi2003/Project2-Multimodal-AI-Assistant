import os
import tempfile
import streamlit as st

from models.vision_model import ask_llava


# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Multimodal AI Assistant",
    page_icon="🤖",
    layout="wide"
)
# ---------------- SIDEBAR ---------------- #

with st.sidebar:

    st.title("🤖 AI Assistant")

    st.markdown("---")

    st.write("### Model")
    st.success("LLaVA")

    st.write("### Framework")
    st.info("Streamlit")

    st.write("### Features")

    st.write("Image Upload")
    st.write("Image Analysis")
    st.write("AI Response")
    st.write("Conversation History")

    st.markdown("---")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []
        st.rerun()
# ---------------- SESSION STATE ---------------- #

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- HEADER ---------------- #

st.title("🤖 Multimodal AI Assistant")

st.markdown("""Analyze images using a locally running Vision Language Model (LLaVA)
powered by Ollama.""")
st.write("Upload an image and ask questions about it.")



uploaded_file = st.file_uploader(
    "Choose an Image",
    type=["png", "jpg", "jpeg"])


if uploaded_file is not None:

    st.image(
        uploaded_file,
        caption="Uploaded Image",
        use_container_width=True)

    question = st.text_input(
        "Ask your question about the image"
    )

    if st.button("Analyze Image"):

        if question.strip() == "":
            st.warning("Please enter a question.")
            st.stop()

        # Save uploaded image temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=os.path.splitext(uploaded_file.name)[1]
        ) as temp_file:

            temp_file.write(uploaded_file.getbuffer())
            temp_path = temp_file.name

        # Ask LLaVA
        with st.spinner("Analyzing image..."):

            answer = ask_llava(
                question,
                temp_path
            )

        # Remove temporary image
        os.remove(temp_path)

        # Save conversation
        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        st.success("Analysis Complete!")



if st.session_state.messages:

    st.divider()

    st.subheader("💬 Conversation")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])
            st.divider()

st.caption("Powered by Ollama • LLaVA • Streamlit")
