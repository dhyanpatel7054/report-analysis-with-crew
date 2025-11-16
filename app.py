import os
import streamlit as st
from crew import create_health_management_crew
import tempfile
# 🔑 Set API keys (you can also keep them in .env for better security)
os.environ["SERPER_DEV_API_KEY"] = "6a8e65427bd2e924e96c5b3bfc4ba6f7ae90a7e9"
os.environ["GOOGLE_API_KEY"] = "AIzaSyA3x828-d2PYer44QyXqpKxFLTGhvrfM7I"

# 🎯 Streamlit page config
st.set_page_config(page_title="Health Report Analyzer", page_icon="🧠")
st.title("🧠 AI Health Management Crew")

st.markdown("""
This AI-powered tool analyzes your medical reports and provides health insights.
Upload your PDF medical report, and the AI will automatically generate a detailed analysis.
""")

# 📄 File uploader for PDF report
uploaded_file = st.file_uploader("Upload your medical report (PDF)", type=["pdf"])

# ▶️ Process when user clicks the button
if st.button("Analyze Report", type="primary"):
    if not uploaded_file:
        st.warning("⚠️ Please upload a PDF file first.")
    else:
        # Save uploaded file temporarily in system temp directory
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(uploaded_file.read())
            temp_pdf_path = tmp.name  # ✅ Absolute path

        st.info("🔍 Analyzing your medical report... Please wait (this may take 30-60 seconds)")

        try:
            # Create crew
            crew = create_health_management_crew()

            # Execute crew process with inputs
            with st.spinner("Processing..."):
                result = crew.kickoff(inputs={
                    "pdf_path": temp_pdf_path
                })

            st.success("✅ Analysis Complete!")
            st.markdown("### Analysis Results")
            st.write(result)

        except Exception as e:
            st.error(f"❌ An error occurred: {str(e)}")

        finally:
            # Always clean up
            if os.path.exists(temp_pdf_path):
                os.remove(temp_pdf_path)
# 🧠 Sidebar Information
with st.sidebar:
    st.markdown("### About")
    st.info("""
    This tool uses AI agents to:
    - 📄 Read your medical reports
    - 🔍 Analyze health metrics
    - 💡 Provide AI-based health insights
    - 🌐 Search for relevant medical information
    """)
    
    st.markdown("### Important Notes")
    st.warning("""
    ⚠️ This tool is for informational purposes only.
    Always consult with healthcare professionals for medical advice.
    """)
