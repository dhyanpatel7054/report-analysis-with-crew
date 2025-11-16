from litellm import completion
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read Gemini API key from .env
gemini_key = os.getenv("GEMINI_API_KEY")

if not gemini_key:
    raise ValueError("❌ GEMINI_API_KEY not found in .env file")

# Configure LiteLLM environment
os.environ["LITELLM_GEMINI_API_KEY"] = gemini_key

# Run a simple completion test
try:
    response = completion(
        model="gemini/gemini-1.5-flash",  # ✅ stable model version
        messages=[
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": "Explain CrewAI in simple terms."},
        ],
    )

    print("✅ Gemini API Response:")
    print(response["choices"][0]["message"]["content"])

except Exception as e:
    print("❌ Error while calling Gemini API:", str(e))
