"""Translate English text to Korean using Naver Papago API."""

import os
import requests

_OFFICIAL_URL = "https://openapi.naver.com/v1/papago/n2mt"


def translate(text: str) -> str:
    """Translate *text* from English to Korean via Naver Papago.

    Reads credentials from environment variables:
        PAPAGO_CLIENT_ID
        PAPAGO_CLIENT_SECRET

    Args:
        text: English text to translate.

    Returns:
        Korean translation string.

    Raises:
        EnvironmentError: If credentials are not set.
        requests.HTTPError: If the API returns a non-2xx status.
        KeyError: If the response JSON is missing expected fields.
    """
    client_id = os.environ.get("PAPAGO_CLIENT_ID")
    client_secret = os.environ.get("PAPAGO_CLIENT_SECRET")

    if not client_id or not client_secret:
        raise EnvironmentError(
            "PAPAGO_CLIENT_ID and PAPAGO_CLIENT_SECRET must be set in the environment."
        )

    headers = {
        "X-Naver-Client-Id": client_id,
        "X-Naver-Client-Secret": client_secret,
    }
    payload = {"source": "en", "target": "ko", "text": text}

    resp = requests.post(_OFFICIAL_URL, headers=headers, data=payload, timeout=10)
    resp.raise_for_status()

    try:
        return resp.json()["message"]["result"]["translatedText"]
    except KeyError as e:
        raise RuntimeError(f"Papago API response format unexpected: {e}") from e
