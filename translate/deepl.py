"""Translate English text to Korean using the DeepL API (fallback translator)."""

import os
import requests

_FREE_URL = "https://api-free.deepl.com/v2/translate"
_PRO_URL = "https://api.deepl.com/v2/translate"


def translate(text: str) -> str:
    """Translate *text* from English to Korean via DeepL.

    Reads the API key from the environment variable DEEPL_API_KEY.
    Automatically selects the free-tier endpoint when the key ends with ':fx',
    otherwise uses the Pro endpoint.

    Args:
        text: English text to translate.

    Returns:
        Korean translation string.

    Raises:
        EnvironmentError: If DEEPL_API_KEY is not set.
        requests.HTTPError: If the API returns a non-2xx status.
        KeyError: If the response JSON is missing expected fields.
    """
    api_key = os.environ.get("DEEPL_API_KEY")
    if not api_key:
        raise EnvironmentError("DEEPL_API_KEY must be set in the environment.")

    url = _FREE_URL if api_key.endswith(":fx") else _PRO_URL
    headers = {"Authorization": f"DeepL-Auth-Key {api_key}"}
    payload = {"text": [text], "source_lang": "EN", "target_lang": "KO"}

    resp = requests.post(url, headers=headers, json=payload, timeout=10)
    resp.raise_for_status()

    try:
        return resp.json()["translations"][0]["text"]
    except (KeyError, IndexError) as e:
        raise RuntimeError(f"DeepL API response format unexpected: {e}") from e
