"""Project drawings in the style of the profile header: one colour and one drawing each.

    uv run --with fonttools assets/banners.py            # cards and stack panel for the profile
    uv run --with fonttools assets/banners.py OUT_DIR    # banners for the project repos
"""
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from build import BLUE, BOLD, INK, PAPER, RED, YELLOW, cross, done, gate, group, line, svg, text

W, L = 1000, 29  # canvas width, label size


def label(s, x, y, fill=INK, anchor="middle", size=L):
    return text(s, x, y, size, fill=fill, anchor=anchor)


def dot(x, y, colour=INK, r=13):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colour}"/>'


def box(x, y, w, h, colour=INK):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{colour}"/>'


def durable():
    y = 330
    return 496, [
        line(f"M70 {y}H545", INK, .2, 1), dot(70, y),
        label("Researcher", 57, y - 36, anchor="start"), label("Coder", 290, y - 36),
        group(1.2, cross(560, y), label("Reviewer killed", 560, y - 36, RED)),
        line(f"M290 {y}V{y+50}Q290 {y+80} 320 {y+80}H680", BLUE, 1.7, .9), dot(290, y),
        group(2.4, dot(480, y + 80, BLUE), label("Reviewer again", 480, y + 126, BLUE)),
        group(2.7, gate(700, y + 80), label("you approve", 700, y + 126)),
        line(f"M727 {y+80}H860", BLUE, 3.6, .4),
        group(4, done(875, y + 80), label("Git branch", 875, y + 126, BLUE)),
    ]


def memory():
    y = 350
    return 470, [
        line(f"M70 {y}H900", INK, .2, 2.4), dot(70, y),
        label("“I live in Bangalore”", 57, y - 40, anchor="start"),
        group(1.7, f'<path d="M50 {y-49}H320" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>',
              label("kept as history", 57, y + 56, RED, "start")),
        group(1.4, dot(500, y), label("“I moved to Pune”", 500, y - 40), label("the fact now", 500, y + 56)),
        group(2.7, done(900, y), label("next session", 940, y - 40, BLUE, "end"),
              label("already knows", 940, y + 56, BLUE, "end")),
    ]


def approval():
    y = 350
    return 470, [
        line(f"M70 {y}H330", INK, .2, .7), dot(70, y),
        label("agent wants to", 57, y - 78, anchor="start"), label("send a $250 credit", 57, y - 42, anchor="start"),
        group(.9, gate(355, y), label("asks on Slack", 355, y + 60)),
        group(1.5, f'<path d="M400 {y}H650" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 24" fill="none"/>',
              label("3 days later", 525, y - 42)),
        group(2.4, dot(690, y, BLUE), label("approved", 690, y + 60, BLUE)),
        line(f"M690 {y}H865", BLUE, 2.6, .5),
        group(3.1, done(880, y), label("sent once", 880, y + 60, BLUE)),
    ]


def postgres():
    a, b, wall = 300, 400, 690
    return 470, [
        label("SELECT", 57, a + 10, anchor="start"), label("DELETE", 57, b + 10, anchor="start"),
        line(f"M190 {a}H880", BLUE, .3, 1.1), line(f"M190 {b}H{wall-30}", INK, .3, .9),
        box(wall - 9, a + 32, 18, 110),
        group(1.5, done(905, a)),
        group(1.2, cross(wall - 32, b), label("Postgres says no", wall + 28, b + 10, RED, "start")),
        label("read-only login", 420, (a + b) // 2 + 10),
    ]


def gateway():
    y = 350
    return 480, [
        line(f"M70 {y}H270", INK, .2, .5), dot(70, y), label("request", 57, y - 40, anchor="start"),
        group(.7, dot(270, y, INK, 24), label("router", 270, y + 66)),
        line(f"M290 {y+10}Q330 {y+70} 390 {y+70}H520", INK, .9, .6),
        group(1.5, cross(540, y + 70), label("small model fails", 580, y + 80, RED, "start")),
        line(f"M540 {y+70}V{y-35}Q540 {y-65} 570 {y-65}H885", BLUE, 2, .9),
        group(2.5, dot(680, y - 65, BLUE), label("large model", 680, y - 13, BLUE)),
        group(3, done(905, y - 65), label("answer + cost", 940, y - 100, BLUE, "end")),
    ]


def orbis():
    cx, cy = 500, 375
    ring = lambda rx, ry: f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="5"/>'
    items = (("notes", -150, -68, -26), ("pages", 150, -68, -26), ("images", 150, 68, 46), ("PDFs", -150, 68, 46))
    return 530, [
        ring(250, 85), ring(140, 48), dot(cx, cy, INK, 40),
        text("Orbis", cx, cy + 8, 25, fill=PAPER, anchor="middle"),
        *[group(.4 + i * .25, dot(cx + x, cy + y, BLUE, 15), label(s, cx + x, cy + y + dy))
          for i, (s, x, y, dy) in enumerate(items)],
        line(f"M125 {cy}H250", BLUE, 1.6, .4), line(f"M775 {cy}H750", BLUE, 1.6, .4),
        label("you", 57, cy + 10, BLUE, "start"), label("your agents", 943, cy + 10, BLUE, "end"),
    ]


def sandbox():
    y = 350
    exits = (("the network", y - 60), ("your files", y))
    return 480, [
        f'<rect x="250" y="{y-95}" width="330" height="190" rx="16" fill="none" stroke="{INK}" stroke-width="9"/>',
        label("AI code", 57, y - 36, anchor="start"), line(f"M70 {y}H290", INK, .2, .6), dot(70, y),
        label("gVisor", 370, y + 10),
        *[part for i, (s, e) in enumerate(exits) for part in (
            line(f"M450 {e}H560", INK, .8 + i * .5, .3),
            group(1.1 + i * .5, cross(580, e, 14), label(s, 630, e + 10, RED, "start")))],
        line(f"M450 {y+60}H690", BLUE, 2, .5),
        group(2.5, done(712, y + 60), label("just the result", 755, y + 70, BLUE, "start")),
    ]


def trajectory():
    a, b, xs = 320, 412, (330, 520, 710)
    return 480, [
        label("golden run", 57, a + 10, anchor="start"), line(f"M{xs[0]} {a}H{xs[2]}", BLUE, .2, .8),
        *[dot(x, a, BLUE) for x in xs],
        *[label(s, x, a - 34) for s, x in zip(("look up", "approve", "refund"), xs)],
        label("your PR", 57, b + 10, anchor="start"), line(f"M{xs[0]} {b}H{xs[2]}", INK, 1.2, .8),
        dot(xs[0], b), dot(xs[2], b), group(1.6, cross(xs[1], b)),
        group(2.1, label("PR blocked", 943, b + 10, RED, "end")),
    ]


BANNERS = {
    "durable-agent-team": ("Durable Agent Team", "Kill the worker. The work carries on.", "#FF9A4D", durable),
    "Agentic_Memory": ("Agentic Memory", "Your agent remembers, and changes its mind.", "#63D2F1", memory),
    "agent-approval-gate": ("Agent Approval Gate", "Nothing risky happens until a human says yes.", "#FF9C8F", approval),
    "postgres-mcp-raw": ("Postgres MCP", "The database enforces the rules, not the prompt.", "#A9C4FF", postgres),
    "llm-cost-gateway": ("LLM Cost Gateway", "Every request routed, backed up and priced.", "#7ADB95", gateway),
    "orbis": ("Orbis", "One folder that you and your agents both read.", "#CDB2FF", orbis),
    "agent-code-sandbox": ("Agent Code Sandbox", "Run the code. Keep the machine.", "#F2A8DC", sandbox),
    "trajectory-eval-gate": ("Trajectory Eval Gate", "Right answer, wrong steps: the build fails.", "#D9DE5A", trajectory),
}
PROBLEMS = {  # card headline on the profile, in reading order
    "durable-agent-team": "It crashes", "agent-approval-gate": "It spends money",
    "agent-code-sandbox": "It runs wild code", "postgres-mcp-raw": "It has your database",
    "Agentic_Memory": "It forgets", "trajectory-eval-gate": "It skips steps",
    "llm-cost-gateway": "It burns cash", "orbis": "It can't see your notes",
}
STACK = (  # one metro line each: name, colour, stations. Twelve stations fill both layouts.
    ("Agents", "#FF9A4D", "LangGraph", "LangChain", "Deep Agents", "MCP", "Temporal", "Claude",
     "Agent SDK", "OpenAI", "Bedrock", "Ollama", "gVisor", "n8n"),
    ("Backend", "#FFC21F", "Python", "Go", "FastAPI", "Pydantic", "Kafka", "Redis",
     "SQS", "SSE", "JSON-RPC", "APScheduler", "Kotlin", "C++"),
    ("Data and documents", "#63D2F1", "DocumentDB", "MongoDB", "Postgres", "pgvector", "MySQL", "SQLite",
     "S3", "Neo4j", "PaddleOCR", "LlamaParse", "Cloud Vision", "PyMuPDF"),
    ("Cloud and edge", "#A9C4FF", "AWS ECS", "ECR", "CodeBuild", "SSM", "CloudWatch", "Cloud Map",
     "Docker", "Kong", "Lua", "Secrets Manager", "nginx", "GitHub Actions"),
    ("Integrations", "#F2A8DC", "Zoho", "SAP", "Xero", "QuickBooks", "NetSuite", "Oracle Fusion",
     "Twilio", "Nylas", "ElevenLabs", "Deepgram", "Freshdesk", "SharePoint"),
    ("Frontend", "#7ADB95", "TypeScript", "React", "Next.js", "Vite", "Tailwind", "Material UI",
     "Auth0", "Zod", "TanStack", "Recharts", "Ant Design", "GrowthBook"),
    ("Quality and ops", "#CDB2FF", "pytest", "Hypothesis", "Vitest", "Playwright", "MSW", "Ruff",
     "Semgrep", "Jaeger", "Grafana", "Prometheus", "Coralogix", "OpenTelemetry"),
)

def fitted(s, size, face):
    """The largest size up to `size` at which `s` fits between the margins."""
    font, _, cmap, hmtx, upm = face
    return min(size, (W - 110) * upm / sum(hmtx[cmap[ord(c)]][0] for c in s))


def banner(name, tagline, colour, draw, tall=0):
    height, parts = draw()
    if tall:  # cards share one height, so they line up in a grid
        parts, height = [f'<g transform="translate(0 {(tall-height)/2:.0f})">', *parts, "</g>"], tall
    out = svg(W, height, "\n".join([text(name, 53, 150, fitted(name, 150, BOLD), BOLD), text(tagline, 57, 212, 38), *parts]))
    out = out.replace("Aman Gupta. I build AI agents that take a crash and keep going.", escape(f"{name}. {tagline}"))
    return out.replace('fill="#FFC21F"/>', f'fill="{colour}"/>', 1)


def stack(width, per_row, size):
    """A metro map: every group is a line, every technology a station. A line longer than
    `per_row` turns round and runs back underneath."""
    parts, left, y, gap = [], 57, 40, 4.4 * size
    step = (width - 2 * left) / per_row
    for name, colour, *stops in STACK:
        y += 2.3 * size
        parts.append(text(name, left, y, 1.45 * size, BOLD, fill=colour))
        y += 1.55 * size
        at = []
        for i in range(len(stops)):
            row, col = divmod(i, per_row)
            at.append((left + step * ((per_row - 1 - col if row % 2 else col) + .5), y + row * gap / 1.35))
        d = f"M{at[0][0]:.0f} {at[0][1]:.0f}"
        for (x0, y0), (x1, y1) in zip(at, at[1:]):
            if y0 == y1:
                d += f"H{x1:.0f}"
            else:  # the turn: out to the side, down, and back in
                side = 1 if x0 > width / 2 else -1
                r = (y1 - y0) / 2
                out = left + step / 2 - r - 25  # past the last label, inside the panel
                d += f"h{side*out:.0f}a{r:.0f} {r:.0f} 0 0 {1 if side > 0 else 0} 0 {2*r:.0f}h{-side*out:.0f}"
        parts.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{size*.34:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        for (x, cy), stop_name in zip(at, stops):
            parts.append(f'<circle cx="{x:.0f}" cy="{cy:.0f}" r="{size*.36:.1f}" fill="{INK}" stroke="{PAPER}" stroke-width="{size*.17:.1f}"/>')
            parts.append(text(stop_name, x, cy + 1.45 * size, size, fill=PAPER, anchor="middle"))
        y = at[-1][1] + 1.7 * size
    out = svg(width, round(y + 40), "\n".join(parts)).replace(f'fill="{YELLOW}"/>', f'fill="{INK}"/>', 1)
    return out.replace("Aman Gupta. I build AI agents that take a crash and keep going.", "What I work with")


if __name__ == "__main__":
    if sys.argv[1:]:
        for repo, spec in BANNERS.items():
            Path(sys.argv[1], f"{repo}.svg").write_text(banner(*spec), encoding="utf-8", newline="\n")
    else:
        here = Path(__file__).parent
        (here / "cards").mkdir(exist_ok=True)
        for repo, problem in PROBLEMS.items():
            name, _, colour, draw = BANNERS[repo]
            card = banner(problem, f"so I built {name}", colour, draw, 530)
            (here / "cards" / f"{repo}.svg").write_text(card, encoding="utf-8", newline="\n")
        (here / "stack.svg").write_text(stack(1000, 6, 20), encoding="utf-8", newline="\n")
        (here / "stack-narrow.svg").write_text(stack(640, 4, 21), encoding="utf-8", newline="\n")
