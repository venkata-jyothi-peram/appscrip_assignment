#  Market Analysis API (FastAPI + Gemini)

An AI-powered FastAPI application that analyzes Indian market sectors using the **Google Gemini API** and returns **structured markdown reports**. The application includes **authentication, rate limiting**, and clean separation of concerns.

---

##  Features

-  Sector-wise Indian market analysis
-  AI-powered insights using Google Gemini
-  Market news / data collection layer
-  Structured markdown reports
-  API key–based authentication
-  Rate limiting per user/session
-  Auto-generated API documentation (Swagger)

---

##  System Architecture

Client
|
| GET /analyze/{sector}
|
FastAPI Application (main.py)
|
├── Authentication Layer (auth.py)
├── Rate Limiting (SlowAPI)
├── Data Collection (data_fetcher.py)
└── AI Analysis (analyzer.py → Gemini API)


### Separation of Concerns
- **API Layer**: Handles HTTP requests and responses (`main.py`)
- **Security Layer**: API key validation (`auth.py`)
- **Data Collection Layer**: Fetches sector-related market/news data (`data_fetcher.py`)
- **AI Analysis Layer**: Uses Gemini API to generate insights (`analyzer.py`)

---

##  Project Structure

trade_api/
│
├── main.py # FastAPI application entry point
├── auth.py # API key authentication
├── data_fetcher.py # Market/news data collection
├── analyzer.py # Gemini AI integration
├── README.md # Project documentation
├── requirements.txt # Project dependencies
├── venv/ # Virtual environment


---

## Installation & Setup

### 1 Navigate to Project Folder

cd C:\Users\hp\OneDrive\Desktop\trade_api


### 2 Create & Activate Virtual Environment (Windows)

python -m venv venv
.\venv\Scripts\Activate

### 3 Install Dependencies

pip install fastapi uvicorn slowapi google-genai requests beautifulsoup4 python-dotenv

### 4 Set Gemini API Key

Create an API key from:
 https://ai.google.dev

Set the environment variable (Windows):
setx GEMINI_API_KEY "YOUR_GEMINI_API_KEY"
Restart PowerShell after setting the key.


### Running the Application

From the project root directory:

uvicorn main:app --reload

Application will be available at:
http://127.0.0.1:8000

### Authentication

This API uses API key authentication.

Required Header
x-api-key: secret123


Requests without a valid API key will receive:

401 Unauthorized

### API Documentation (Swagger UI)

Open in browser:

http://127.0.0.1:8000/docs

Steps:

1. Click Authorize 🔐

2. Enter:
    secret123

3. Execute the API endpoint

### API Endpoint

GET /analyze/{sector}

Analyzes the given Indian market sector and returns a markdown report.

Example Request
GET /analyze/technology

Headers
x-api-key: secret123

Rate Limit
5 requests per minute per user

### Sample Response (Markdown)
# Technology Sector Analysis

## Market Overview
The Indian technology sector continues to show stable growth driven by digital transformation.

## Key Drivers
- IT services exports
- Cloud computing adoption
- AI and automation

## Opportunities
- SaaS growth
- Startup ecosystem expansion

## Risks
- Global economic uncertainty
- Currency fluctuations

## Outlook
The medium to long-term outlook for the sector remains positive.

### Security & Rate Limiting

Authentication: API key via request headers

Rate Limiting: 5 requests per minute per client IP (SlowAPI)

Error Handling:

    401 – Unauthorized (invalid/missing API key)

    429 – Too Many Requests (rate limit exceeded)

Graceful fallback if Gemini API is unavailable

### AI Integration (Gemini)

Uses Google Gemini API for market analysis

Dynamically generates insights based on sector-specific data

Produces human-readable, structured markdown output

Handles API quota or failures gracefully