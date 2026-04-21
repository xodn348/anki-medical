"""AnkiConnect REST client — talks to the local Anki desktop add-on."""

import requests

_ANKI_CONNECT_URL = "http://localhost:8765"


def _invoke(action: str, **params) -> object:
    """Send a single JSON-RPC-style request to AnkiConnect.

    Args:
        action: AnkiConnect action name (e.g. 'addNote').
        **params: Action parameters forwarded as the 'params' field.

    Returns:
        The 'result' field from the AnkiConnect response.

    Raises:
        requests.ConnectionError: If Anki is not running.
        RuntimeError: If AnkiConnect returns a non-null error field.
    """
    payload = {"action": action, "version": 6, "params": params}
    try:
        resp = requests.post(_ANKI_CONNECT_URL, json=payload, timeout=5)
    except requests.exceptions.ConnectionError as exc:
        raise RuntimeError(
            "Cannot connect to AnkiConnect. Please open Anki desktop and ensure "
            "the AnkiConnect add-on is installed."
        ) from exc
    resp.raise_for_status()

    body = resp.json()
    if body.get("error") is not None:
        raise RuntimeError(f"AnkiConnect error: {body['error']}")
    return body["result"]


def ensure_deck(deck_name: str) -> None:
    """Create *deck_name* if it does not already exist."""
    _invoke("createDeck", deck=deck_name)


def add_card(front: str, back: str, deck: str = "Medical English") -> int:
    """Add a Basic note (front / back) to *deck* and return the new note ID.

    Args:
        front: Card front — English medical term.
        back: Card back — Korean meaning.
        deck: Anki deck name. Created automatically if absent.

    Returns:
        Integer note ID assigned by Anki.

    Raises:
        RuntimeError: If AnkiConnect rejects the note (e.g. duplicate).
    """
    ensure_deck(deck)
    note = {
        "deckName": deck,
        "modelName": "Basic",
        "fields": {"Front": front, "Back": back},
        "options": {"allowDuplicate": False},
        "tags": ["medical-english"],
    }
    return _invoke("addNote", note=note)


def card_exists(front: str, deck: str = "Medical English") -> bool:
    """Return True if a note with *front* already exists in *deck*."""
    query = f'deck:"{deck}" front:"{front}"'
    note_ids = _invoke("findNotes", query=query)
    return len(note_ids) > 0
