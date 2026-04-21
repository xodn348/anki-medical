"""Fetch medical terms from the NCBI MeSH API (no API key required)."""

import requests

_BASE_URL = "https://id.nlm.nih.gov/mesh/lookup/descriptor"


def fetch_terms(query: str = "disease", limit: int = 20) -> list[str]:
    """Return up to *limit* MeSH descriptor names matching *query*.

    Args:
        query: Free-text search passed to the MeSH lookup API.
        limit: Maximum number of terms to return.

    Returns:
        List of English medical term strings.

    Raises:
        requests.HTTPError: If the API returns a non-2xx status.
    """
    params = {"label": query, "match": "contains", "limit": limit}
    resp = requests.get(_BASE_URL, params=params, timeout=10)
    resp.raise_for_status()

    data = resp.json()
    return [item["label"] for item in data]
