"""
DSPy and LLM configuration. Handles secure API key loading from environment variables.
"""
import os
import dspy
from .config import LONGCAT_API_KEY_ENV

# Load API key securely from environment
LONGCAT_API_KEY = os.getenv(LONGCAT_API_KEY_ENV)
if not LONGCAT_API_KEY:
    raise EnvironmentError(f"{LONGCAT_API_KEY_ENV} not set in environment.")

# Configure LLM (Longcat via OpenAI-compatible API)
lm = dspy.LM(
    model="openai/LongCat-Flash-Chat",
    api_key=LONGCAT_API_KEY,
    api_base="https://api.longcat.chat/openai/v1"
)

dspy.settings.configure(lm=lm, adapter=dspy.XMLAdapter())
