from fastapi import FastAPI

from app.gemini_client import client

from app.routes.shorten import router as shorten_router
from app.routes.redirect import router as redirect_router

from app.schemas import SummaryRequest

from app.scraper import scrape_text
from app.llm import summarize_url

app = FastAPI(
    title="AI URL Shortener API",
)

app.include_router(shorten_router)


@app.get("/")
def home():

    return {
        "message": "AI URL Shortener API is running 🚀"
    }


@app.get("/test-llm")
def test_llm():

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Say hello in one short sentence.",
    )

    return {
        "response": response.text
    }


@app.post("/ai-summary")
def ai_summary(data: SummaryRequest):

    text = scrape_text(data.url)

    summary = summarize_url(text)

    return {
        "url": data.url,
        "summary": summary,
    }


# KEEP THIS LAST
app.include_router(redirect_router)