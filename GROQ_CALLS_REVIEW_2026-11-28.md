# The Groq calls against Groq's documentation, 2026-11-28

Step 4 of the second best-practice round (`TODO_CHECKLIST.md` §7). `core/llm.py` (`GroqAdvisor`) and `core/stt.py` (`GroqTranscriber`) read beside Groq's current documentation. Read-only: no code was changed. Nothing here was run against Groq; the project has never made a real call, and no key was used.

## The finding that matters

**G1. The default advice model is no longer served to ordinary keys.** `DEFAULT_LLM_MODEL` is `llama-3.3-70b-versatile` (`core/config.py:23`, also `.env.example:19`). Groq's deprecation page lists it with a shutdown date of 16 August 2026 for free and developer-tier usage, and the models page now shows it as an enterprise model ("Contact Sales"). Groq's recommended replacement is `openai/gpt-oss-120b`. With a normal key, every advice request would fail from the first chunk of the first real call: the transcript would still appear, the cue would not, and the pill would show "Error". The transcription default, `whisper-large-v3-turbo`, is current.

This is the open checklist line §2.4 "Confirm the default model IDs", now answered. The fix is a small step of its own (the default, `.env.example`, the tests and documents that name the model). `ALFRED_LLM_MODEL` in `.env` already overrides the default, so a user can work around it today.

## All findings

| # | Finding | In the code | Groq's documentation | On the checklist |
| :--- | :--- | :--- | :--- | :--- |
| G1 | Default advice model retired for free and developer keys | `core/config.py:23`, `.env.example:19` | Deprecations: shutdown 08/16/26, replacement `openai/gpt-oss-120b`. Models: listed as Enterprise | §2.4 "Confirm the default model IDs" (open) |
| G2 | The reply is not asked for as JSON | `chat.completions.create(model=, messages=)` and nothing else | `response_format` with a JSON schema; `strict: true` guarantees the schema on `openai/gpt-oss-20b` and `-120b`; `{"type": "json_object"}` on other models | §2.4 "Token limit and JSON response mode"; §6 R4; §4.1 low, the almost-JSON reply |
| G3 | No limit on the length of the reply | no `max_completion_tokens` | The examples set `max_completion_tokens`; the model's own maximum is 65,536 | the same §2.4 line |
| G4 | Two requests for every 5 seconds of speech, against per-minute and per-day limits | one transcription and one advice request per chunk; chunk 5 s; about 800 tokens of instructions and context sent with each advice request | Rate limits: see the table below | §2.4 "Debounce"; §2.3 "Rate-limit back-off"; §2.2 "Voice-activity detection to skip silence" |
| G5 | A 5-second chunk is billed as 10 seconds | `DEFAULT_CHUNK_SECONDS = 5.0` | Speech to text: "Minimum billed length 10 seconds" | **new line**, §2.3 |
| G6 | A failure that will never pass is treated like one that will | every exception is caught alike, shown as a toast, and the next chunk tries again after 1 second | The SDK raises typed errors: 401 `AuthenticationError`, 404 `NotFoundError`, 400 `BadRequestError` (will not pass), 429 `RateLimitError`, `APIConnectionError`, `APITimeoutError`, 5xx (may pass) | **new line**, §2.4 |
| G7 | Timeout and retries | `Groq(timeout=30.0, max_retries=1)` in both classes | Defaults are 60 seconds and 2 retries with exponential back-off; time-outs, connection errors, 408, 409, 429 and 5xx are retried | Aligned. Done lines in §2.3 and §2.4 |
| G8 | No language is sent with the audio | `transcriptions.create(file=, model=)` | "Supplying the input language in ISO-639-1 format will improve accuracy and latency" | §2.3 "Language hint" (open) |
| G9 | No prompt is sent with the audio | the same call | `prompt`, up to 224 tokens, for context and the spelling of unfamiliar words | not listed; an idea for the triage step, not a fault |
| G10 | Audio format | 16 kHz, mono, 16-bit WAV (`core/audio.py`, `pcm_to_wav`) | Audio is downsampled to 16 kHz mono; "for lower latency, convert your files to wav" | Aligned |
| G11 | Two HTTP clients, never closed | each class builds its own `Groq(...)` on first use | The client closes its connections when garbage-collected; `.close()` and a context manager exist | not listed; harmless at this size |
| G12 | The key | read from the environment or `.env`, removed from error messages | "so that your API key is not stored in source control" | Aligned |

## G4 in numbers

A meeting with continuous speech makes 12 transcription requests and 12 advice requests a minute (every transcribed chunk asks for advice).

| Limit, as published | Advice (`openai/gpt-oss-120b`) | Transcription (`whisper-large-v3-turbo`) | What ALFRED sends |
| :--- | :--- | :--- | :--- |
| Rate-limits page (the lower set) | 30 requests a minute, 1,000 a day, 8,000 tokens a minute | 20 requests a minute, 2,000 a day, 7,200 audio seconds an hour | 12 a minute of each |
| Models page, Developer plan | 1,000 requests a minute, 250,000 tokens a minute | 400 requests a minute, 400,000 audio seconds an hour | the same |

- On the lower set, the daily request limit for advice is reached after about 83 minutes of speech in a day (1,000 / 12), and for transcription after about 167 minutes.
- Tokens: the system prompt built from `context/` is 3,205 characters, roughly 800 tokens (estimated at four characters a token, not measured with a tokenizer). With the transcript window and a reply, a request is about 1,100 tokens, so 12 a minute is about 13,000 tokens a minute, above an 8,000-a-minute limit within the first minute. On the Developer plan this is far inside the limit.
- The two pages do not give the same numbers and the exact limits are per account, so these are bounds, not predictions. A real call (§6 R1) will show which applies.
- Silence is sent too: there is no check for speech before a chunk is uploaded, so a quiet minute still costs 12 transcription requests.

## What follows from it

Nothing below is done; each would be its own small step, and the order is a proposal.

1. **G1: change the default advice model to `openai/gpt-oss-120b`**, Groq's named replacement. It is also one of the models on which strict JSON output is guaranteed, which makes G2 simple. `openai/gpt-oss-20b` is the cheaper and faster alternative; the choice is the owner's.
2. **G2 and G3 together** (§6 R4): send `response_format` and `max_completion_tokens`, with the fake client asserting both.
3. **G6**: sort failures into "will not pass" (stop asking, say what is wrong: the key, the model) and "may pass" (keep the present behaviour).
4. **G4**: debounce advice and skip silence. These are the lines already open; the numbers above are the reason to do them before long real calls.
5. **G5 and G8**: decide the chunk length with the latency measurement (§6 R5), and send a language.

## Sources

Read on 2026-11-28: Groq [deprecations](https://console.groq.com/docs/deprecations), [models](https://console.groq.com/docs/models), [rate limits](https://console.groq.com/docs/rate-limits), [structured outputs](https://console.groq.com/docs/structured-outputs), [speech to text](https://console.groq.com/docs/speech-to-text), and the `groq-python` [README](https://github.com/groq/groq-python) (errors, retries, timeouts). `max_completion_tokens` and `json_object` were looked up through Context7's HTTP API (`/websites/console_groq`). The Context7 MCP server is still signed out in Ink.
