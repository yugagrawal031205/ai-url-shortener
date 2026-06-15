🚀 AI URL Shortener API

An AI-powered URL Shortener built with FastAPI, Redis, and Google Gemini, featuring intelligent webpage summarization, rate limiting, and click analytics.

✨ Features

* 🔗 Shorten long URLs into compact shareable links
* 🚀 Redirect users using generated short URLs
* 📊 Track click analytics for every shortened URL
* ⚡ Rate limiting using Redis to prevent abuse
* 🤖 AI-powered webpage summarization using Google Gemini
* 🌐 Web scraping with BeautifulSoup for extracting webpage content
* 🔥 Fast REST API built with FastAPI
* ✅ GitHub Actions CI for automated workflow checks

⸻

🛠️ Tech Stack

* Backend: FastAPI
* Programming Language: Python
* Caching & Storage: Redis
* AI Model: Google Gemini API
* Web Scraping: BeautifulSoup4
* HTTP Client: Requests
* CI/CD: GitHub Actions

⸻

📂 Project Structure

ai-url-shortener/
│
├── app/
│   ├── routes/
│   │   ├── shorten.py
│   │   └── redirect.py
│   ├── utils/
│   │   └── rate_limiter.py
│   ├── gemini_client.py
│   ├── llm.py
│   ├── main.py
│   ├── redis_client.py
│   ├── schemas.py
│   └── scraper.py
│
├── tests/
├── requirements.txt
├── .env
└── README.md

⸻

⚙️ Installation

Clone the repository:

git clone https://github.com/yugagrawal031205/ai-url-shortener.git
cd ai-url-shortener

Create a virtual environment:

python -m venv venv

Activate it:

macOS / Linux

source venv/bin/activate

Windows

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

⸻

🔑 Environment Variables

Create a .env file in the project root.

REDIS_HOST=localhost
REDIS_PORT=6379
GEMINI_API_KEY=your_gemini_api_key

⸻

▶️ Running the Server

Start Redis locally.

Then run:

uvicorn app.main:app --reload

Swagger documentation will be available at:

http://127.0.0.1:8000/docs

⸻

📌 API Endpoints

Home

GET /

Returns API status.

⸻

Shorten URL

POST /shorten

Example request:

{
  "url": "https://fastapi.tiangolo.com/"
}

Example response:

{
  "short_code": "abc123",
  "short_url": "http://localhost:8000/abc123"
}

⸻

Redirect

GET /{code}

Redirects to the original URL and increments the click counter.

⸻

Click Analytics

GET /stats/{code}

Example response:

{
  "short_code": "abc123",
  "original_url": "https://fastapi.tiangolo.com/",
  "clicks": 15
}

⸻

AI Webpage Summary

POST /ai-summary

Example request:

{
  "url": "https://fastapi.tiangolo.com/"
}

Example response:

{
  "url": "https://fastapi.tiangolo.com/",
  "summary": "- FastAPI is a modern Python framework.\n- It supports asynchronous programming.\n- It automatically generates API documentation."
}

⸻

🔥 Redis Usage

This project demonstrates multiple practical Redis use cases:

* URL storage
* Rate limiting
* Click analytics

⸻

🤖 AI Integration

Google Gemini is used to generate concise summaries of webpages.

The application:

1. Fetches webpage content.
2. Extracts readable text using BeautifulSoup.
3. Sends the extracted content to Gemini.
4. Returns an AI-generated summary.

⸻

🚀 CI/CD

GitHub Actions automatically runs on every push and pull request to verify project setup and dependency installation.

⸻

📄 License

This project is available under the MIT License.
