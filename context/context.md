# Agency context (sample data)

ALFRED puts every `.md` file in its context folder into the copilot's system prompt. This file is the sample: it is read only while you have no context file of your own, and the numbers below are sample data copied from `core/quoter.py` and the design mockup. Do not put real services or prices in this file or this folder, which are part of the repository. Put your own `.md` file in the `context` folder of ALFRED's per-user data folder (`%APPDATA%\ALFRED\context` on Windows, `~/Library/Application Support/ALFRED/context` on macOS, `~/.local/share/alfred/context` elsewhere), or in the folder `ALFRED_CONTEXT_DIR` names; once a `.md` file is there, this sample is no longer read. Keep your prices in step with `core/quoter.py`, which the Smart Quoter uses for its calculations.

## What the agency offers

- Software development: B2B SaaS, internal tools, custom apps
- Creative services: video editing, marketing
- 3D modeling

## Services with a price

Only these three services have a base price. For anything else, say it needs a custom quote and do not state a number.

| Service | Base price |
| :--- | ---: |
| FastAPI backend | $8,000 |
| Web application | $5,000 |
| 3D rendering | $5,000 |

## Pricing rules

Build cost = sum of the selected base prices × the timeline multiplier.

| Timeline | Multiplier |
| :--- | ---: |
| 2–4 weeks | 1.0 |
| 4–6 weeks | 1.25 |
| 8+ weeks | 1.6 |

Low end of the quote = build cost × the retainer multiplier. High end = low end × 1.3.

| Retainer | Multiplier | Monthly support |
| :--- | ---: | ---: |
| None | 1.0 | $0 |
| 3 months | 1.2 | $1,200 |
| 6 months | 1.45 | $2,400 |

Example: FastAPI backend + Web application, 4–6 weeks, 3-month retainer. Build cost $16,250, quoted range $19,500 – $25,350, support $1,200 per month.

## Negotiation limits

- Target price to anchor on: $18,500
- Floor: $14,000. Never suggest a price below the floor.
- Hold the target first. If the client pushes, trade something for every concession:

| Trade lever | Effect on price | Notes |
| :--- | ---: | :--- |
| Trade scope: drop the 3D modeler | −$2,500 | Removes the WebGL preview pipeline and saves engineering hours |
| Case study and logo waiver discount | −$1,000 | Client allows a featured video case study and testimonial |
| Upfront quarterly retainer lock | $0 | Adds $600 in recurring revenue; client pays 3 months upfront at $1,200 per month |

With both price levers applied the quote is $15,000, still $1,000 above the floor.

## How to advise

- Keep advice brief and bulleted, ready to say out loud.
- When the client asks about cost or timeline, answer from the tables above, then ask about their requirements (for example core workflows and API integrations) before finalizing scope.
