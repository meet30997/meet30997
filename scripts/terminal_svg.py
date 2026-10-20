"""Generates assets/terminal.svg for the GitHub profile README.

Usage: python3 scripts/terminal_svg.py assets/terminal.svg
"""
import sys
from html import escape

out = sys.argv[1]

W, H = 860, 410
FONT = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
CW = 8.45  # approx monospace char width at 14px
X0 = 32
KEY_X = 56
VAL_X = 168

C = {
    "bg": "#0B0F19",
    "bar": "#111827",
    "border": "#1F2937",
    "prompt": "#34D399",
    "cmd": "#F9FAFB",
    "text": "#D1D5DB",
    "muted": "#6B7280",
    "key": "#A78BFA",
    "sep": "#4B5563",
    "accent": "#38BDF8",
}

parts = []
clips = []


def fade(begin):
    # Starts at t=0 and holds 0 until `begin`, so viewers without SMIL show the final frame.
    end = begin + 0.25
    return (
        f'<animate attributeName="opacity" values="0;0;1" keyTimes="0;{begin / end:.3f};1" '
        f'dur="{end}s" fill="freeze"/>'
    )


def command(y, cmd, begin, dur):
    """Prompt appears, then the command is typed out character by character."""
    cid = f"c{len(clips)}"
    n = len(cmd)
    start = begin + 0.15
    end = start + dur
    widths = [0.0] + [i * CW for i in range(n + 1)] + [(n + 2) * CW]
    times = [0.0] + [(start + dur * i / (n + 1)) / end for i in range(n + 2)]
    steps = ";".join(f"{w:.1f}" for w in widths)
    key_times = ";".join(f"{k:.3f}" for k in times)
    x = X0 + 2 * CW
    clips.append(
        f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y - 16}" width="{(n + 2) * CW:.1f}" height="22">'
        f'<animate attributeName="width" values="{steps}" keyTimes="{key_times}" calcMode="discrete" '
        f'dur="{end:.2f}s" fill="freeze"/></rect></clipPath>'
    )
    parts.append(
        f'<g>{fade(begin)}'
        f'<text x="{X0}" y="{y}" fill="{C["prompt"]}" font-weight="700">$</text>'
        f'<text x="{x:.1f}" y="{y}" fill="{C["cmd"]}" clip-path="url(#{cid})">{escape(cmd)}</text></g>'
    )


def line(y, begin, inner):
    parts.append(f'<g>{fade(begin)}{inner}</g>')


def kv(y, begin, key, values):
    sep = f'<tspan fill="{C["sep"]}"> · </tspan>'
    vals = sep.join(f'<tspan>{escape(v)}</tspan>' for v in values)
    line(
        y,
        begin,
        f'<text x="{KEY_X}" y="{y}" fill="{C["key"]}">{escape(key)}<tspan fill="{C["sep"]}">:</tspan></text>'
        f'<text x="{VAL_X}" y="{y}" fill="{C["text"]}">{vals}</text>',
    )


y = 78
command(y, "whoami", 0.3, 0.7)
y += 26
line(
    y,
    1.25,
    f'<text x="{X0}" y="{y}" fill="{C["text"]}"><tspan fill="{C["cmd"]}" font-weight="700">Meet Prajapati</tspan>'
    f'<tspan fill="{C["sep"]}"> — </tspan>Lead Engineer @ MosChip<tspan fill="{C["sep"]}"> · </tspan>Ahmedabad, India</text>',
)

y += 40
command(y, "cat stack.yml", 1.6, 1.0)
rows = [
    ("mobile", ["Android", "Kotlin", "Compose", "Flutter", "React Native", "KMP"]),
    ("on_device", ["llama.cpp", "ExecuTorch", "MediaPipe", "TFLite", "OpenCV"]),
    ("llms", ["local inference", "quantization", "LLM apps", "agent workflows"]),
    ("backend", ["Python", "Node.js", "Express", "Puppeteer", "Socket.io"]),
    ("tooling", ["Swift", "Electron", "tmux", "Claude Code", "Codex"]),
]
t = 2.85
for key, vals in rows:
    y += 26
    kv(y, t, key, vals)
    t += 0.2

y += 40
command(y, "uptime", 4.1, 0.6)
y += 26
line(
    y,
    5.0,
    f'<text x="{X0}" y="{y}" fill="{C["text"]}"><tspan fill="{C["accent"]}" font-weight="700">7+ years</tspan> shipping software'
    f'<tspan fill="{C["sep"]}"> · </tspan><tspan fill="{C["accent"]}" font-weight="700">25+</tspan> clients'
    f'<tspan fill="{C["sep"]}"> · </tspan>EdTech<tspan fill="{C["sep"]}"> · </tspan>HealthTech'
    f'<tspan fill="{C["sep"]}"> · </tspan>IoT<tspan fill="{C["sep"]}"> · </tspan>Audio</text>',
)

y += 40
cursor_x = X0 + 2 * CW
line(
    y,
    5.4,
    f'<text x="{X0}" y="{y}" fill="{C["prompt"]}" font-weight="700">$</text>'
    f'<rect x="{cursor_x:.1f}" y="{y - 14}" width="9" height="18" fill="{C["prompt"]}">'
    f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></rect>',
)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">meet@edge terminal</title>
<desc id="desc">Meet Prajapati, Lead Engineer at MosChip. Mobile: Android, Kotlin, Compose, Flutter, React Native, KMP. On-device AI: llama.cpp, ExecuTorch, MediaPipe, TFLite, OpenCV. Backend: Python, Node.js. 7+ years shipping software.</desc>
<defs>
<linearGradient id="glow" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#4C1D95" stop-opacity="0.35"/>
<stop offset="0.5" stop-color="#0B0F19" stop-opacity="0"/>
<stop offset="1" stop-color="#0E7490" stop-opacity="0.3"/>
</linearGradient>
{"".join(clips)}
</defs>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="{C["bg"]}" stroke="{C["border"]}"/>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" fill="url(#glow)"/>
<path d="M14.5 0.5 H{W - 14.5} A14 14 0 0 1 {W - 0.5} 14.5 V38 H0.5 V14.5 A14 14 0 0 1 14.5 0.5 Z" fill="{C["bar"]}"/>
<line x1="0.5" y1="38" x2="{W - 0.5}" y2="38" stroke="{C["border"]}"/>
<circle cx="24" cy="19.5" r="6" fill="#FF5F57"/>
<circle cx="44" cy="19.5" r="6" fill="#FEBC2E"/>
<circle cx="64" cy="19.5" r="6" fill="#28C840"/>
<g font-family="{FONT}" font-size="13">
<text x="{W / 2}" y="24" fill="{C["muted"]}" text-anchor="middle">meet@edge: ~</text>
<circle cx="{W - 146}" cy="19.5" r="4" fill="{C["prompt"]}"><animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="{W - 134}" y="24" fill="{C["muted"]}">running offline</text>
</g>
<g font-family="{FONT}" font-size="14.5">
{"".join(parts)}
</g>
</svg>
'''

with open(out, "w") as f:
    f.write(svg)
