# anki-medical

의학 영어 단어를 자동으로 Anki 플래시카드로 만드는 CLI 도구.

Automatically creates Anki flashcards for medical English vocabulary.
- Front: English term
- Back: Korean meaning

## Quick Start

1. Install Anki desktop + AnkiConnect add-on (code: 2055492159)
2. Clone and install:
   ```bash
   git clone https://github.com/xodn348/anki-medical.git
   cd anki-medical
   pip install -r requirements.txt
   ```
3. Set up API keys:
   ```bash
   cp .env.example .env
   # Edit .env — add Papago and/or DeepL keys
   ```
4. Run:
   ```bash
   python anki_medical.py
   ```

## Quick Start

1. Install Anki desktop + AnkiConnect add-on (code: 2055492159)
2. Clone and install:
   ```bash
   git clone https://github.com/xodn348/anki-medical.git
   cd anki-medical
   pip install -r requirements.txt
   ```
3. Set up API keys:
   ```bash
   cp .env.example .env
   # Edit .env — add Papago and/or DeepL keys
   ```
4. Run:
   ```bash
   python anki_medical.py
   ```

## Prerequisites

- Python 3.8+
- [Anki desktop](https://apps.ankiweb.net/) installed and **running**
  - Anki must be open when the script is executed. If it is not running, the script will show:
    `Please open Anki and ensure AnkiConnect add-on is installed.`
- [AnkiConnect add-on](https://ankiweb.net/shared/info/2055492159) (add-on code: 2055492159)
  - AnkiConnect must be running at `localhost:8765`

## Installation

```bash
git clone <repo-url>
cd anki-medical
pip install -r requirements.txt
```

## Configuration

```bash
cp .env.example .env
```

Edit `.env` and fill in your API keys:

| Variable | Description |
|---|---|
| `PAPAGO_CLIENT_ID` | Naver Papago API client ID (primary translator) |
| `PAPAGO_CLIENT_SECRET` | Naver Papago API client secret |
| `DEEPL_API_KEY` | DeepL API key (fallback translator) |

> Note: Papago free tier allows 10,000 characters/day.

### API Key Fallback Behavior

- **Papago** is the primary translator.
- **DeepL** is used as a fallback if Papago fails or its keys are not set.
- If neither key is configured, translation will fail with an error.

### Obtaining API Keys

**Papago (Naver)**
1. Sign up at the [Naver Developers Console](https://developers.naver.com).
2. Create an application and enable the **Papago NMT API**.
3. Copy the client ID and secret into `.env`.

**DeepL**
1. Sign up for the free tier at [https://www.deepl.com/pro-api](https://www.deepl.com/pro-api).
   - Free tier includes 500,000 characters/month.
2. Copy your API key into `.env`.

## Usage

```bash
# Canonical example — fetch 20 terms matching "disease" into "Medical English" deck
python anki_medical.py --count 20 --query "disease" --deck "Medical English"

# Use all defaults (count=20, query="disease", deck="Medical English")
python anki_medical.py

# Custom query and deck
python anki_medical.py --query "cardiology" --deck "Cardiology Terms"
```

### CLI Flags

| Flag | Default | Description |
|---|---|---|
| `--query` | `"disease"` | Search term used to fetch MeSH vocabulary |
| `--count` | `20` | Number of terms to fetch and add |
| `--deck` | `"Medical English"` | Name of the Anki deck to add cards to |

## Project Structure

```
anki-medical/
├── sources/        # Word source modules (MeSH API, etc.)
├── translate/      # Translation modules (Papago, DeepL)
├── anki/           # AnkiConnect integration
├── anki_medical.py # CLI entry point
├── requirements.txt
└── .env.example
```
