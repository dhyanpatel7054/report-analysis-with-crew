import os
import streamlit as st
import PyPDF2
from langchain_google_genai import ChatGoogleGenerativeAI

st.set_page_config(page_title="🏥 Health Insights Agent", page_icon="💊", layout="wide")

# --- Fix for non-scrollable screen ---
st.markdown("""
<style>
/* Enable full-page scroll */
html, body, [data-testid="stAppViewContainer"], [data-testid="stVerticalBlock"], [data-testid="stHorizontalBlock"] {
    height: auto !important;
    overflow-y: auto !important;
}
[data-testid="stSidebar"] {
    overflow-y: auto !important;
}
</style>
""", unsafe_allow_html=True)

st.title("🏥 Health Insights Agent")
st.markdown("Analyze medical reports and get health insights powered by **Gemini** and **LangChain**.")

# --- Sidebar ---
with st.sidebar:
    st.header("⚙️ Settings")

    api_key = st.text_input(
        "🔑 Google API Key",
        type="password",
        help="Get one from https://aistudio.google.com/app/apikeys"
    )
    model_type = st.selectbox("Model", ["gemini-2.5-flash", "gemini-2.5-pro"])
    temperature = st.slider("Temperature", 0.0, 1.0, 0.2)
    st.divider()
    st.info("💡 Upload a PDF or TXT medical report and click 'Start Analysis'.")

if not api_key:
    st.warning("Please enter your Google API key in the sidebar to begin.")
    st.stop()

# --- File Upload ---
uploaded_file = st.file_uploader("📄 Upload medical report (PDF or TXT)", type=["pdf", "txt"])
if not uploaded_file:
    st.stop()

# --- Read file content ---
try:
    if uploaded_file.type == "application/pdf":
        reader = PyPDF2.PdfReader(uploaded_file)
        content = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    else:
        content = uploaded_file.getvalue().decode("utf-8", errors="ignore")
except Exception as e:
    st.error(f"Error reading file: {e}")
    st.stop()

if not content.strip():
    st.error("No readable text found in the uploaded file.")
    st.stop()

with st.expander("👁️ Preview Report Content"):
    st.text_area("Report Preview", content[:1000] + ("..." if len(content) > 1000 else ""), height=200)

# --- Initialize Gemini LLM ---
llm = ChatGoogleGenerativeAI(
    model=model_type,
    temperature=temperature,
    google_api_key=api_key
)

# --- Run Analysis ---
if st.button("🚀 Start Analysis", use_container_width=True):
    with st.spinner("Analyzing your report..."):
        try:
            def extract_text(result):
                if hasattr(result, "content"):
                    return result.content
                elif isinstance(result, dict) and "content" in result:
                    return result["content"]
                return str(result)

            # Call Gemini directly
            result1 = llm.invoke(f"""
            Analyze this medical report and extract key sections:
            1. Patient Information
            2. Test Findings
            3. Abnormal Results
            4. Critical Concerns
            5. Summary
            REPORT:
            {content}
            """)

            result2 = llm.invoke(f"""
            Provide health insights and recommendations based on the report:
            1. General Health Summary
            2. Key Health Concerns
            3. Lifestyle Recommendations
            4. Preventive Advice
            REPORT:
            {content}
            """)

            result3 = llm.invoke(f"""
            Suggest educational medication information related to any findings:
            1. Common Medications
            2. Dosage Guidelines
            3. Side Effects
            4. Warnings and Contraindications
            REPORT:
            {content}
            """)

            final_report = f"""
            ## 🧬 Medical Report Analysis
            {extract_text(result1)}

            ## 💡 Health Insights
            {extract_text(result2)}

            ## 💊 Medication Information
            {extract_text(result3)}

            ---
            ⚠️ *This analysis is for informational purposes only. Consult your doctor for medical decisions.*
            """

            st.success("✅ Analysis Complete!")
            st.text_area("📋 Full Analysis Report", final_report, height=600)
            st.download_button("📥 Download Full Report", final_report, "health_report.txt")

        except Exception as e:
            st.error(f"❌ Error during analysis: {e}")
