# Product Requirements Document (PRD): Agency Copilot Notch

## 1. Project Context & Vision

**Background:** We are launching a multifaceted digital agency offering software development (B2B SaaS, internal tools, custom apps), creative services (video editing, marketing), and 3D modeling.
**The Problem:** During live client meetings, context-switching to look up pricing, formulate technical answers, or write notes disrupts the flow.
**The Solution:** "Agency Copilot" — a persistent, unobtrusive "Dynamic Island" style notch at the top center of the Windows desktop. It acts as an AI-powered assistant (a localized "Jarvis") that listens to client meetings, provides real-time negotiation/technical advice, and calculates project quotes on the fly.
**Development Style:** AI-assisted "vibe coding." Prioritize speed of execution, high performance, and low latency over traditional legacy backend architectures.

## 2. Core Features (MVP)

### 2.1 The "Notch" UI (Desktop Overlay)

* **Form Factor:** A sleek, borderless, frameless, always-on-top window anchored to the top-center of the screen.

* **Idle State:** A minimal pill shape (like iOS Dynamic Island).

* **Active State:** Expands smoothly via animation when triggered by voice activity, a hotkey, or a click to display insights.

* **Theme:** Dark mode, modern, minimal text, using intuitive icons.

### 2.2 Live Meeting Copilot

* **Native Audio Capture:** Captures microphone and system audio locally without relying on web browser APIs.

* **Real-time Transcription:** Streams audio chunks to a high-speed transcription service to capture the client's questions and the user's answers.

* **Contextual AI Guidance:** The LLM analyzes the live transcript against the agency's services. It pushes brief, bulleted advice to the Notch (e.g., "Client is asking about timelines for a custom SaaS. Suggest 4-6 weeks and pivot to asking about their API requirements.").

### 2.3 Smart Quoter (Dynamic Pricing Engine)

* **Instant Calculation:** UI elements (dropdowns or quick-type commands) in the expanded notch to select: Services (e.g., FastAPI backend, 3D rendering), Timeline, and Retainer length.

* **Output:** Instantly calculates and displays a quoted price range based on our agency's internal pricing logic, helping the user answer "How much will this cost?" without hesitating.

## 3. Architecture & Tech Stack (Zero-Cost, High-Speed)

To achieve zero infrastructure cost while maintaining blazing-fast AI responses, we will use the following stack:

* **Application Framework:** `Python` with `PyQt6` or `CustomTkinter`. This allows for true native OS integration, transparent window rendering, and system-level hotkeys (`keyboard` library).

* **Audio Capture:** `pyaudio` or `sounddevice` (Python libraries) to capture native system and mic audio.

* **Transcription (Speech-to-Text):** **Groq Whisper API**. Groq's LPU inference engine processes Whisper transcription almost instantly and offers a generous free tier.

* **Intelligence (LLM):** **Groq API (Llama 3 8B or 70B)**. Provides near-instant text generation for the copilot's advice and quote generation.

* **Local Memory (Future-proofing):** A local `context` folder containing Markdown files (pricing rules, service descriptions, past meeting summaries). The AI assistant should read from this folder to populate the system prompt, setting the foundation for a lightweight Retrieval-Augmented Generation (RAG) system.

## 4. Implementation Steps for AI Coding Assistant

1. **Step 1: The Native Notch Shell:** Initialize a Python project. Create the PyQt6 borderless, always-on-top, transparent window that anchors to the top center of the screen. Add basic expand/collapse animations.

2. **Step 2: Audio & Transcription Pipeline:** Implement an audio recording thread that captures 5-second rolling chunks of audio and sends them to the Groq Whisper API, printing the transcribed text to the console.

3. **Step 3: The LLM Brain:** Create a system prompt generator that reads from a local `context.md` file. Pipe the transcribed text to the Groq Llama 3 API with instructions to generate short, punchy meeting advice.

4. **Step 4: UI Integration:** Route the LLM's advice back to the PyQt6 Notch UI, allowing the user to see real-time tips seamlessly during a call.

5. **Step 5: The Quoter:** Add a secondary tab/view in the expanded Notch with sliders/dropdowns for generating quick price estimates.