from app.gemini_client import client


def summarize_url(text: str) -> str:

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=f"""
        Summarize the following webpage content in 3-4 concise bullet points.

        {text}
        """,
    )

    return response.text