import os
import json

from dotenv import load_dotenv
import google.generativeai as genai

from weatherapi_service import get_weather

# Load environment variables
load_dotenv()

# Configure Gemini
genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Load model
model = genai.GenerativeModel("gemini-2.5-flash")


# ----------------------------------------
# Extract city, crop and intent
# ----------------------------------------
def extract_information(question):

    prompt = f"""
Extract the following information from the user's question.

Return ONLY valid JSON.

Fields:

city
crop
intent

Question:

{question}

Example:

{{
"city":"Akola",
"crop":"soybean",
"intent":"sowing"
}}
"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    # Remove markdown if Gemini adds it
    text = text.replace("```json", "")
    text = text.replace("```", "")

    return json.loads(text)


# ----------------------------------------
# Generate farming advice
# ----------------------------------------
def generate_advice(question):

    try:

        info = extract_information(question)

        city = info.get("city")
        crop = info.get("crop")
        intent = info.get("intent")

        weather = get_weather(city)

        if weather is None:
            return "Unable to fetch weather information."

        prompt = f"""
You are an expert agricultural advisor.

User Question:

{question}

Crop:

{crop}

Intent:

{intent}

Current Weather:

Temperature:
{weather['temperature']} °C

Humidity:
{weather['humidity']} %

Condition:
{weather['condition']}

Wind Speed:
{weather['wind_speed']} km/h

UV Index:
{weather['uv']}

Forecast:

{weather['forecast']}

Provide practical and detailed advice to the farmer.

Include:

1. Whether the action should be performed.
2. Weather risks.
3. Rain possibility.
4. Precautions.
5. Best practices.
"""

        response = model.generate_content(prompt)

        return response.text

    except Exception as e:

        return f"Error: {e}"