# tools.py
from crewai_tools import FileReadTool, SerperDevTool

# --- PDF Reader Tool ---
# This tool can read text from PDFs, TXT, CSV, etc.
pdf_reader_tool = FileReadTool()

# --- Search Tool ---
# SerperDevTool requires SERPER_DEV_API_KEY in your .env
tavily_search_tool = SerperDevTool()

# --- Optional Aliases for backwards compatibility ---
PDFReaderTool = pdf_reader_tool
TavilySearchTool = tavily_search_tool
