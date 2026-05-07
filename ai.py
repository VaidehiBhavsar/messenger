from google import genai

client = genai.Client(api_key="AIzaSyCwZzkaywpS_Pl8myPEep5YgdCL221da00")


def suggest_reply(message, tone):

    prompt = f"""
    Suggest 5 short replies.

    Message: {message}

    Tone: {tone}

    Keep replies short.
    """

    response = client.models.generate_content(
        model="gemini-1.5-flash-latest",
        contents=prompt
    )

    return response.text