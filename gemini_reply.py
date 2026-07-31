import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Configure the Gemini API client using the environment variable
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    # If the API key is not set, we configure it with an empty string/None to let the SDK raise its error
    genai.configure(api_key="")

# Instantiate the standard Gemini-1.5-flash model
model = genai.GenerativeModel("gemini-1.5-flash")

def generate_reply(customer_email):
    """
    Analyzes the customer email to detect category and priority, and drafts
    a professional support response. Returns a dictionary containing:
    - category
    - priority
    - reply
    """
    prompt = f"""
You are an AI customer support agent.

Analyze this customer email:

{customer_email}

Do these 3 tasks:

1. Detect category.
Choose ONLY one:
- PAYMENT ISSUE
- ORDER ISSUE
- REFUND ISSUE
- ACCOUNT ISSUE
- GENERAL QUERY

2. Detect priority.
Choose ONLY one:
- HIGH
- MEDIUM
- LOW

3. Generate a professional customer support reply.

Return ONLY JSON format:
{{
  "category": "",
  "priority": "",
  "reply": ""
}}
"""

    try:
        # Check if API key exists before call
        if not api_key:
            raise ValueError("GEMINI_API_KEY environment variable is missing. Please set it in your .env file.")

        # Request generation forcing JSON mime-type to ensure valid JSON structure
        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )

        result = response.text
        data = json.loads(result)

        # Standardize and validate response keys
        category = data.get("category", "GENERAL QUERY").upper().replace("-", "").strip()
        priority = data.get("priority", "MEDIUM").upper().replace("-", "").strip()
        reply = data.get("reply", "").strip()

        # Validate category choice
        valid_categories = ["PAYMENT ISSUE", "ORDER ISSUE", "REFUND ISSUE", "ACCOUNT ISSUE", "GENERAL QUERY"]
        if category not in valid_categories:
            category = "GENERAL QUERY"

        # Validate priority choice
        valid_priorities = ["HIGH", "MEDIUM", "LOW"]
        if priority not in valid_priorities:
            priority = "MEDIUM"

        # Validate reply content
        if not reply:
            reply = "Thank you for reaching out. We have received your inquiry and our support team will handle it shortly."

        return {
            "category": category,
            "priority": priority,
            "reply": reply
        }

    except Exception as e:
        print(f"[Gemini Reply Error]: {e}")
        # Fallback safe dictionary if API/JSON parse fails
        return {
            "category": "GENERAL QUERY",
            "priority": "MEDIUM",
            "reply": "Thank you for contacting customer support. We have received your message and will reply as soon as possible."
        }
