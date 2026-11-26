# ALFRED Agency Copilot & Workspace — Feature & Architecture Manual

## Overview & System Architecture
**ALFRED** is a dual-layer desktop intelligence suite engineered specifically for high-velocity agency founders, partners, and sales leads during live client discovery and scoping calls.

The system operates across two interconnected layers:
1. **The Dynamic Island Notch HUD (Foreground Layer):** An Apple-inspired, borderless, always-on-top desktop overlay anchored to the top bezel. It captures microphone and system audio locally, streams speech chunks to ultra-low-latency transcription (Groq Whisper), and renders real-time negotiation cues, dynamic pricing guardrails, and tactical responses.
2. **The Executive Agency Workspace Dashboard (Background Layer):** A comprehensive centralized command center that acts as the source of truth for deal pipelines, historical revenue trajectories, active scoping proposals, and local RAG context.

---

## 1. Top Dynamic Island Notch HUD (Desktop Overlay)

The Notch HUD is designed to sit discreetly over native desktop video apps (Google Meet, Zoom, Teams) without obstructing participant video tiles or presentation tools.

### 1.1 Persistent Header & Status Bar
* **App Monogram & Identifier (`A ALFRED`):** Visual anchor verifying that the background AI engine is active and bound to the host process.
* **`• LISTENING` Badge:** Live emerald pulse indicator indicating real-time bi-directional audio capture (local mic + client system loopback via WASAPI/CoreAudio).
* **`• DEALS DB CONNECTED` Badge:** Real-time WebSocket connection state to the agency's deal tracker and PostgreSQL/Notion database.
* **Active Meeting Context Title (`Acme · SaaS discovery & MVP negotiation`):** Context label derived automatically from your synced calendar invite or active meeting room URL.
* **Close / Collapse Button (`✕`):** Collapses the expanded HUD down into a compact Dynamic Island pill anchored flush against the top display bezel (can also be toggled with `Esc` or `⌘K` / `Alt+Space`).

---

### 1.2 Mode Navigation Tabs
* **`Live copilot` (Active Tab):** The primary heads-up display during live calls, streaming real-time prompts, transcript snippets, and recommended counter-offers.
* **`Negotiation •`:** Dedicated view breaking down target quote anchors, minimum acceptable margin floors, permissible concessions, and tradeable scope levers.
* **`Deals CRM [Sync]`:** Instant ledger interface displaying proposal stage, probability rating, and CRM synchronization logs.
* **`Privacy`:** Security controls for audio channel management, screen-sharing protection (preventing client visibility of AI cues), and LLM zero-retention mode.

---

### 1.3 Real-Time Guidance & Scoping Cards
* **Timer (`01:24 elapsed`):** Granular elapsed meeting stopwatch for timeboxing discovery phases and pacing pricing questions.
* **`SAY THIS NEXT · REAL-TIME CUE` Box:**
  * High-priority teleprompter card highlighting the exact phrasing recommended to address the client's latest query without fumbling.
  * *Example Cue:* *"A six-week MVP is completely achievable at $18,500. Let's confirm your core workflows and API integrations first before finalizing scoping."*
  * **`TARGET $18.5K` Pill:** Immediate visual reinforcement of the price anchor to prevent premature discounting.
* **`LEVERAGE DETECTED` Intelligence Banner:**
  * **`High Power` Pill:** Real-time assessment of negotiation balance based on client urgency and timeline constraints.
  * **Tactical Directive:** Actionable rule derived from agency playbooks (*"Client has firm 6-week launch. Hold target price; trade scope if pushed."*).
  * **`Open Matrix →` Button:** One-click shortcut expanding the deep-dive trade-off matrix modal (e.g., swapping deliverables, adjusting payment terms).
* **`WHY THIS SUGGESTION` Accordion (`Show details ⌄`):**
  * Expandable rationale showing which local RAG documents (`pricing_rules.md`, `past_deals.md`) triggered the pricing strategy.
* **`LIVE TRANSCRIPT` Card (`Open full ↗`):**
  * Displays the latest speech-to-text chunk captured from the client (*“Could you build the platform in six weeks? And what kind of budget would we be looking at?”*).
  * `Open full ↗` launches the rolling searchable transcript modal.

---

### 1.4 Primary Action Triggers & System Controls
* **`Negotiate & Estimate →` Button (Primary White CTA):**
  * Opens the Smart Quoter engine to customize deliverables (backend, frontend, 3D assets), adjust delivery rush multipliers, and recalculate margins.
* **`Save Deal` Button (Secondary Glass CTA):**
  * Creates an immediate draft record in the Deal Database with pre-populated client name, quoted range ($18,500), transcript snapshot, and action items.
* **`• Mic + system: On` Indicator:** Confirms dual-channel hardware capture is functional.
* **`• Visible in screen shares ▾` Dropdown:**
  * Toggles window display affinity (`SetWindowDisplayAffinity` on Windows / `NSWindowSharingNone` on macOS) to render the Notch completely invisible when sharing desktop screens with clients.
* **`Esc to collapse` Keycap Prompt:** Global escape reminder to minimize HUD instantly into the bezel pill.

---

## 2. Background Agency Workspace Dashboard

The underlying workspace dashboard runs continuously in the background, synchronizing data captured during calls and feeding contextual knowledge into live copilot sessions.

### 2.1 Top Workspace Bar
* **Brand Logo & Tagline (`ALFRED · YOUR AGENCY. IN SYNC.`):** Unified identity banner.
* **Meeting Room / Date Display (`Tuesday, Nov 10`):** System clock and calendar sync status.
* **`• Deals Ledger Active` Status:** Background worker indicator monitoring ongoing CRM pipeline health.
* **`Toggle Copilot ⌘K` Button:** Global desktop shortcut button to summon or minimize the Notch HUD.
* **`Deals Database` Button:** Opens the complete relational deals archive and revenue ledger.
* **`+ New meeting` Button:** Initiates an ad-hoc scoping session, calendar link import, or audio diagnostic test.

---

### 2.2 Left Sidebar & Connected Integrations
* **Navigation Links:**
  * **`Overview` (Active):** High-level agency vitals, deal trajectories, and upcoming client sessions.
  * **`Meetings`:** Historical call archives with AI summaries, audio recordings, and extracted action items.
  * **`Deals & Pipeline [Sync]`:** Active proposal tracker with stage management, deal size, win probabilities, and contract links.
  * **`Projects`:** Active billable client engagements post-close.
  * **`Quotes`:** Reusable pricing templates, day rates, and modular service bundles.
  * **`Knowledge`:** Internal agency wiki and markdown repository for RAG ingestion.
* **Connected Status Nodes:**
  * **`• Local context`:** Verifies local markdown documents (`pricing_rules.md`, `agency_services.md`) are loaded into vector memory.
  * **`• Deals CRM database synced`:** Validates bi-directional sync with HubSpot, Notion, or internal PostgreSQL databases.
  * **`• Pricing rules & margin guard active`:** Enforces automated flags against sub-margin discounting during live calls.

---

### 2.3 Executive Metric & Pipeline Cards
* **`Pipeline value` KPI Card:**
  * **Valuation Display (`$104,900`):** Aggregated total value of all proposals currently active in discovery or awaiting signature.
  * **`LIVE SYNC` Pill:** Indicates real-time recalculation upon new meeting entries.
  * **Summary Note (`7 deals • including Acme ($18.5k)`):** Immediate attribution of the active meeting to the overall pipeline.
* **Pipeline Sub-Metrics:**
  * **`Weighted: $78.6k`:** Risk-adjusted pipeline value factoring in close probabilities.
  * **`Open Notch CRM ↗` Button:** Opens a pop-up ledger filter focusing exclusively on deals touched in the last 24 hours.

---

### 2.4 Revenue Performance & Forecasting Curve
* **Visual Graph:** 6-month trailing historical revenue chart with projected trajectory based on pending proposals.
* **Timeframe Selector (`Last 6 months`):** Toggles between trailing 3-month, 6-month, or full-year financial views.
* **Current Marker (`Nov (+$18.5k Acme)`):** Visual indicator demonstrating the exact uplift the Acme deal will contribute upon execution.

---

### 2.5 Current Active Engagement Card
* **Header & Identifier (`Acme · SaaS discovery & pricing`):** Dedicated focus panel synchronizing live with the ongoing meeting.
* **Status Badges (`Live Now • 01:24 active`):** Confirms live telemetry streaming between the call and the dashboard.
* **`Target Anchor: $18,500`:** Primary pricing benchmark locked in by agency leadership.
* **`Tactics Ready: 3 scope trade levers`:** Pre-configured concession levers (e.g., removing custom animations, phasing multi-tenant auth) prepared for rapid deployment.
* **`Open Negotiation Matrix →` CTA Button:** Full-width button providing granular control over pricing rules and margin guards.

---

### 2.6 Deals Ledger & Next Action Tracking
* **`NEXT ACTION · HUD SYNC` Table:**
  * **`Send SOW with $18.5k Anchor` (`Synced ✓`):** Automated follow-up task queued directly from the live meeting's recommendations.
  * **`Schedule architecture review` / `Prepare security addendum`:** Downstream staging tasks for technical agency team members.
* **Recent Meetings & Intelligence Logs (`View all →`):**
  * Historical index tracking client meetings, project focus areas, timestamps, durations, and AI-generated status tags (*Listening*, *Summary ready*, *Quote drafted*).

---

## 3. Keyboard Shortcuts & Native Controls Reference

| Shortcut | Context | Function |
| :--- | :--- | :--- |
| `⌘K` / `Alt+Space` | Global Desktop | Toggle Notch between collapsed Dynamic Island pill and expanded HUD |
| `Esc` | Notch Active | Collapse Notch HUD back into the screen bezel |
| `⌥Q` | Live Call | Open Smart Quoter dynamic pricing calculator |
| `⌥M` | Live Call | Mute/unmute microphone feed capture |
| `Enter` | Real-Time Cue | Copy recommended speaking cue to clipboard |
| `⌘S` | Live Call | Instantly save active proposal to Deals Database |
