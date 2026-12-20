import os
import aiohttp


async def translate_to_russian(text):
    if not text or not text.strip():
        return text

    api_key = os.getenv("DEEPL_AUTH_KEY")

    if not api_key:
        print("DeepL API key is missing")
        return text

    url = "https://api-free.deepl.com/v2/translate"

    data = {
        "text": [text],
        "target_lang": "RU"
    }

    headers = {
        "Authorization": f"DeepL-Auth-Key {api_key}"
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url,
                data=data,
                headers=headers,
                timeout=30
            ) as response:

                if response.status != 200:
                    print("DeepL error:", response.status)
                    return text

                result = await response.json()
                return result["translations"][0]["text"]

    except Exception as error:
        print("Translation error:", error)
        return text
