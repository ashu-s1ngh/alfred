# core/quoter.py  — no PyQt, imported by notch now and dashboard later
BASE = {"FastAPI backend": 8000, "Web application": 5000, "3D rendering": 5000}
WEEK = {"2–4 weeks": 1.0, "4–6 weeks": 1.25, "8+ weeks": 1.6}
RET  = {"None": (1.0, 0), "3 months": (1.2, 1200), "6 months": (1.45, 2400)}

def quote(services, timeline, retainer):
    build = sum(BASE.get(s, 0) for s in services) * WEEK[timeline]
    mult, support = RET[retainer]
    lo, hi = int(build * mult), int(build * mult * 1.3)
    return lo, hi, int(build), support