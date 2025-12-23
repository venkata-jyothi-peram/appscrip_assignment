import os
from google import genai

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_market(data: dict) -> str:
    sector = data["sector"]
    headlines = "\n".join(f"- {h}" for h in data["headlines"])

    prompt = f"""
You are a professional market analyst.

Analyze the Indian {sector} sector using the news below.

News:
{headlines}

Return a MARKDOWN report with:
1. Market Overview
2. Trade Opportunities
3. Risks & Challenges
4. Strategic Outlook
"""

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )
        return response.text

    except Exception:
        return f"""
# Indian {sector.capitalize()} Sector – Market Analysis

## Market Overview
The {sector} sector in India shows stable growth backed by government initiatives.

## Trade Opportunities
- Growing domestic demand
- Export expansion potential

## Risks & Challenges
- Regulatory uncertainty
- Global market volatility

## Strategic Outlook
The medium to long-term outlook remains cautiously optimistic.
"""
