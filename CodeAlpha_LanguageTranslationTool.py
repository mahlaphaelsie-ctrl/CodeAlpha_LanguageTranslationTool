import streamlit as st
import deepl
import os
import time

st.set_page_config(
    page_title="GeoLengua",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.title("🌋 GeoLengua")
st.subheader("Geoscientific Literature & Report Translator")
st.write("Upload geological reports or articles (up to 30 pages) to translate them while preserving map layouts, charts, and structural tables.")

API_KEY = "DEEPL_API_KEY"

SOURCE_LANGUAGES = {
    "Auto-Detect Language": None,
    "Spanish": "ES",
    "French": "FR",
    "German": "DE",
    "Italian": "IT",
    "Portuguese": "PT",
    "Chinese": "ZH",
    "Japanese": "JA",
    "Russian": "RU"
}

TARGET_LANGUAGES = {
    "English (US)": "EN-US",
    "English (UK)": "EN-GB",
    "Spanish": "ES",
    "French": "FR",
    "German": "DE",
    "Italian": "IT",
    "Portuguese": "PT",
    "Chinese": "ZH",
    "Japanese": "JA"
}

col_lang1, col_lang2 = st.columns(2)

with col_lang1:
    source_label = st.selectbox("📄 Translate From:", list(SOURCE_LANGUAGES.keys()))
    source_code = SOURCE_LANGUAGES[source_label]

with col_lang2:
    target_label = st.selectbox("🌐 Translate To:", list(TARGET_LANGUAGES.keys()))
    target_code = TARGET_LANGUAGES[target_label]

uploaded_file = st.file_uploader(
    "Drag and drop your geological report here", 
    type=["pdf", "docx", "pptx"]
)

if uploaded_file is not None and API_KEY != "DEEPL_API_KEY":
    
    st.info(f"📄 File uploaded successfully: {uploaded_file.name}")
    
    if st.button("🚀 Start Geological Translation"):
        
        os.makedirs("temp_files", exist_ok=True)
        
        input_path = os.path.join("temp_files", uploaded_file.name)
        output_path = os.path.join("temp_files", f"Translated_{uploaded_file.name}")
        
        with open(input_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
            
        try:
            with st.spinner("⏳ Connecting to DeepL and uploading document..."):
                translator = deepl.Translator(API_KEY)
                
                handle = translator.translate_document_from_filepath(
                    input_path,
                    output_path,
                    source_lang=source_code,
                    target_lang=target_code
                )
                
            st.success("✅ Translation completed successfully!")
            
            with open(output_path, "rb") as file:
                translated_bytes = file.read()
                
            with open(input_path, "rb") as file:
                original_bytes = file.read()
                
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📄 Original Document")
                st.download_button(
                    label="⬇️ Download Original",
                    data=original_bytes,
                    file_name=uploaded_file.name,
                    mime="application/octet-stream"
                )
                
            with col2:
                st.markdown("### 🌐 Translated Document")
                st.download_button(
                    label="⬇️ Download Translation",
                    data=translated_bytes,
                    file_name=f"Translated_{uploaded_file.name}",
                    mime="application/octet-stream"
                )
                
        except Exception as e:
            st.error(f"❌ An error occurred during translation: {e}")
