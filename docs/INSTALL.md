# Install checklist

Run `python scripts/check_setup.py` after each step. It shows only "ready" or "missing", never a key.

## Needed now (Phase 1)

| Item | Status on 16 Dec 2026 | How |
| --- | --- | --- |
| Git | Installed (2.53) | - |
| Python 3.11 or newer | Installed (3.13.13) | - |
| Node.js 20 or newer + npm | Installed (Node 24.14, npm 11.11) | - |
| Microsoft PowerPoint + Word | Installed | Used to render slide previews |

## Needed later

### Tesseract OCR: Phase 6
1. Download the Windows installer from the UB Mannheim build (linked from https://github.com/tesseract-ocr/tesseract, "Installing Tesseract").
2. Install to the default `C:\Program Files\Tesseract-OCR`.
3. Tick "Add to PATH", or add that folder to PATH yourself.
4. Open a new terminal: `tesseract --version`.

### Ollama: Phase 7
1. Install from https://ollama.com/download (Windows).
2. Turn off cloud features: in Ollama settings, switch off cloud / sign-in features (the setting is named in the current Ollama docs; we will confirm it in Phase 7).
3. Do not pull models yet. Phase 7 checks the current model names and pulls only allowlisted ones.
4. Check: `ollama --version`.

## Free API keys

Type each key into `.env` yourself (copy `.env.example` to `.env`). Never paste a key into the chat.

### Gemini: Phase 5
1. Go to https://aistudio.google.com/ and sign in with a Google account.
2. Choose "Get API key", then "Create API key" in a **new project**.
3. **Do not link a billing account.** If any screen asks for a card or offers a paid tier, stop and skip it.
4. Your actual free limits are shown in AI Studio (usage / rate-limit page for the project) and summarised at https://ai.google.dev/gemini-api/docs/rate-limits.
5. Note: on the free tier Google may use prompts to improve its products. The app sends only `open` material, so this is acceptable, but it is one more reason the privacy gate matters.

### Tavily: Phase 5
1. Sign up at https://app.tavily.com/ on the free plan (no card).
2. Copy the API key from the dashboard into `TAVILY_API_KEY`.

### YouTube Data API v3: Phase 8
1. Go to https://console.cloud.google.com/ and create a project. You can reuse the Gemini project. Do not add billing.
2. APIs & Services, then Library, then "YouTube Data API v3", then Enable.
3. APIs & Services, then Credentials, then Create credentials, then API key.
4. Restrict the key: API restrictions, YouTube Data API v3 only.
5. Put it in `YOUTUBE_API_KEY`. The default quota is 10,000 units a day; one search costs 100 units, so about 100 searches.

These URLs and steps come from memory and were not checked online in Phase 0. They will be checked against the official docs in the phase that uses each one.
