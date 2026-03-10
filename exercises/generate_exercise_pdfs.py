from pathlib import Path
import html


OUT_DIR = Path("/home/moebius/Documents/international-product-launch/exercises")
PDF_DIR = OUT_DIR / "pdf"
HTML_DIR = OUT_DIR / "html"


EXERCISES = [
    {
        "slug": "01-budget-pitch",
        "title": "Exercise 1. International Launch Review + Budget Pitch",
        "subtitle": "Sessei Atelier Companion as a phased international digital-service launch",
        "accent": "#284b63",
        "kpis": [("Priority markets", "3"), ("3-year ROI", "56.9%"), ("Break-even", "Year 2")],
        "bullets": [
            "Launch the app as a lean international service, not a heavy retail expansion.",
            "Main financial challenge: balancing premium UX with disciplined build cost.",
            "Use AI-first delivery to compress time-to-market and reduce engineering overhead.",
            "Prioritize France, the UK, and the US for credibility, scale, and upside.",
        ],
        "table_headers": ["Pitch pillar", "Decision"],
        "table_rows": [
            ["Market choice", "France first, then UK, then US"],
            ["Capital logic", "Minimal CAPEX, selective fixed investment"],
            ["Technology logic", "MVP first, authentication layer phased"],
            ["Profit logic", "Retention, personalization, repeat purchase"],
        ],
        "chart_title": "Illustrative budget logic",
        "chart_kind": "bars",
        "chart_labels": ["Product", "Marketing", "Compliance", "Retention"],
        "chart_values": [32, 28, 14, 26],
        "conclusion": "The project is attractive because the international rollout is digital, controllable, and compatible with a high-margin luxury positioning.",
    },
    {
        "slug": "02-cost-classification",
        "title": "Exercise 2. Cost Classification Workshop",
        "subtitle": "Distinguishing fixed, variable, one-time, and recurring costs",
        "accent": "#4e7a71",
        "kpis": [("One-time costs", "4"), ("Recurring costs", "4"), ("Main risk", "Scope creep")],
        "bullets": [
            "App architecture and legal setup are fixed one-time costs.",
            "Cloud hosting and blockchain certificate issuance are variable recurring costs.",
            "Customer support is recurring and must scale with user adoption.",
            "Misclassifying feature experiments as structural costs would distort profitability.",
        ],
        "table_headers": ["Budget item", "Classification"],
        "table_rows": [
            ["Initial app architecture", "Fixed / One-time"],
            ["Cloud hosting", "Variable / Recurring"],
            ["Customer support", "Fixed / Recurring"],
            ["Authentication issuance", "Variable / Recurring"],
        ],
        "chart_title": "Cost structure split",
        "chart_kind": "donut",
        "chart_labels": ["Fixed one-time", "Fixed recurring", "Variable recurring"],
        "chart_values": [35, 25, 40],
        "conclusion": "The most important managerial discipline is keeping optional technology experimentation out of the recurring core cost base.",
    },
    {
        "slug": "03-allocation-impact",
        "title": "Exercise 3. Allocation vs Impact Matrix",
        "subtitle": "Prioritizing spending based on strategic value",
        "accent": "#d6a556",
        "kpis": [("Priority items", "4"), ("Avoid items", "2"), ("Core insight", "ROI first")],
        "bullets": [
            "Core UX, CRM integration, and care services create high impact at manageable cost.",
            "Large events and metaverse-heavy features create weak returns at this stage.",
            "Influencer work should be selective and CAC-driven, not broad awareness spending.",
            "The matrix supports disciplined capital allocation under uncertainty.",
        ],
        "table_headers": ["Item", "Decision"],
        "table_rows": [
            ["Core UX and onboarding", "Prioritize"],
            ["CRM integration", "Prioritize"],
            ["Large physical launch event", "Avoid"],
            ["Metaverse buildout", "Avoid"],
        ],
        "chart_title": "Impact / cost positioning",
        "chart_kind": "matrix",
        "chart_labels": ["Core UX", "CRM", "Events", "Metaverse"],
        "chart_values": [(78, 35), (82, 28), (30, 80), (22, 88)],
        "conclusion": "This exercise points to the same conclusion as the wider business case: protect high-impact, low-complexity investments first.",
    },
    {
        "slug": "04-budget-allocation-simulation",
        "title": "Exercise 4. Budget Allocation Simulation",
        "subtitle": "Recommended split for a EUR 10M global launch envelope",
        "accent": "#b85c38",
        "kpis": [("Budget envelope", "€10M"), ("Contingency", "10%"), ("Largest bucket", "Marketing")],
        "bullets": [
            "Marketing remains the largest category, but only within a measured CAC framework.",
            "Engineering stays substantial because the app must be credible at launch.",
            "Customer service and compliance are essential in luxury and cannot be underfunded.",
            "A 10% contingency reserve protects the project from rollout volatility.",
        ],
        "table_headers": ["Category", "% of budget"],
        "table_rows": [
            ["Marketing and growth", "25%"],
            ["Product and engineering", "22%"],
            ["Content and storytelling", "12%"],
            ["Contingency", "10%"],
        ],
        "chart_title": "Budget allocation",
        "chart_kind": "bars",
        "chart_labels": ["Mkt", "Product", "Content", "Compliance", "CX", "Cont."],
        "chart_values": [25, 22, 12, 7, 8, 10],
        "conclusion": "The allocation confirms a profitability-first model: balanced growth investment with visible protection for risk and customer experience.",
    },
    {
        "slug": "05-sample-budget-outline",
        "title": "Exercise 5. Sample 12-Month Budget Outline",
        "subtitle": "Lean first-year rollout budget for Sessei Atelier Companion",
        "accent": "#284b63",
        "kpis": [("Year 1 budget", "€760k"), ("MVP principle", "Yes"), ("Markets", "France beta")],
        "bullets": [
            "The first year focuses on MVP delivery, not feature abundance.",
            "Marketing remains controlled and tied to high-value customer acquisition.",
            "Support and legal are deliberately funded early to protect brand trust.",
            "The Year 1 budget is lean enough to validate adoption without overcommitting capital.",
        ],
        "table_headers": ["Category", "Budget EUR"],
        "table_rows": [
            ["Product development", "220,000"],
            ["Marketing launch", "180,000"],
            ["AI tooling", "90,000"],
            ["Contingency", "60,000"],
        ],
        "chart_title": "Year 1 budget outline",
        "chart_kind": "bars",
        "chart_labels": ["Product", "Marketing", "AI", "Legal", "Support", "Cont."],
        "chart_values": [220, 180, 90, 55, 40, 60],
        "conclusion": "The design of the first-year budget is intentionally conservative so that Sessei can validate product-market fit before wider scale.",
    },
    {
        "slug": "06-priority-framework",
        "title": "Exercise 6. Budget Allocation Simulation, Version 2",
        "subtitle": "Priority framework by function and underfunding risk",
        "accent": "#4e7a71",
        "kpis": [("High-priority functions", "5"), ("Main risk", "Low adoption"), ("Reserve", "High")],
        "bullets": [
            "Product, marketing, CRM, legal, and contingency are high priority.",
            "Repair coordination is medium priority but remains important for the luxury promise.",
            "Authentication is differentiating, but should not crowd out UX or retention investment.",
            "This framework clarifies what can be delayed and what cannot.",
        ],
        "table_headers": ["Function", "Risk if underfunded"],
        "table_rows": [
            ["Product", "Weak UX and low adoption"],
            ["CRM", "Low repeat revenue"],
            ["Legal", "Trust and compliance issues"],
            ["Contingency", "Budget overrun"],
        ],
        "chart_title": "Priority levels",
        "chart_kind": "bars",
        "chart_labels": ["Product", "CRM", "Legal", "Mkt", "Repair", "Auth"],
        "chart_values": [95, 90, 88, 92, 62, 68],
        "conclusion": "In a lean model, underfunding retention or compliance is more dangerous than underfunding optional technology prestige.",
    },
    {
        "slug": "07-case-study-analysis",
        "title": "Exercise 7. Case Study Analysis",
        "subtitle": "Financial metrics and scenario analysis for Sessei",
        "accent": "#d6a556",
        "kpis": [("Key metrics", "9"), ("Best case", "High adoption"), ("Worst case", "Feature overbuild")],
        "bullets": [
            "Customer acquisition cost, conversion, AOV, and repeat purchase are central metrics.",
            "The best case combines strong personalization uptake with disciplined acquisition.",
            "The worst case comes from overbuilding technology before validating usage.",
            "The likely case supports break-even during Year 2.",
        ],
        "table_headers": ["Scenario", "Outcome"],
        "table_rows": [
            ["Best", "Year 2 break-even exceeded"],
            ["Likely", "Disciplined rollout, Year 2 break-even"],
            ["Worst", "Delayed profitability due to weak onboarding"],
            ["Management response", "Tight MVP and phased scale"],
        ],
        "chart_title": "Scenario outcomes",
        "chart_kind": "bars",
        "chart_labels": ["Best", "Likely", "Worst"],
        "chart_values": [88, 64, 28],
        "conclusion": "The scenario analysis shows that the business case depends more on adoption discipline than on pure technology ambition.",
    },
    {
        "slug": "08-build-your-plan",
        "title": "Exercise 8. Build Your Plan",
        "subtitle": "Market-level risk mapping and mitigation roadmap",
        "accent": "#b85c38",
        "kpis": [("Markets", "3"), ("Reserve", "7%"), ("Top risk", "US CAC")],
        "bullets": [
            "France is the best market for beta refinement and service validation.",
            "The UK requires disciplined media testing because of premium category competition.",
            "The US offers the largest upside, but also the highest CAC and compliance complexity.",
            "A 7% reserve protects against acquisition inflation, delays, and legal adaptation costs.",
        ],
        "table_headers": ["Market", "Major risk"],
        "table_rows": [
            ["France", "Slow adoption among traditional luxury buyers"],
            ["United Kingdom", "High competitive noise"],
            ["United States", "High CAC and privacy exposure"],
            ["Cross-market", "Vendor overruns and scope delays"],
        ],
        "chart_title": "Market risk intensity",
        "chart_kind": "bars",
        "chart_labels": ["France", "UK", "US"],
        "chart_values": [42, 58, 84],
        "conclusion": "The roadmap is straightforward: prove the model in France, optimize in the UK, and scale to the US only after retention and CAC are credible.",
    },
    {
        "slug": "09-risk-assessment",
        "title": "Exercise 9. Risk Assessment Case Study",
        "subtitle": "Probability-impact analysis adapted to Sessei",
        "accent": "#284b63",
        "kpis": [("High-probability risks", "2"), ("High-impact risks", "3"), ("Mitigation rule", "MVP first")],
        "bullets": [
            "Scope creep is the most structurally dangerous risk because it damages both timeline and economics.",
            "CAC inflation can erode profitability rapidly if the US is scaled too early.",
            "Privacy failures would damage trust and create legal exposure.",
            "Low activation after download is a product and CRM problem, not only a media problem.",
        ],
        "table_headers": ["Risk", "Mitigation"],
        "table_rows": [
            ["Feature scope creep", "Phase roadmap and MVP discipline"],
            ["CAC inflation", "Owned channels and referrals first"],
            ["Privacy non-compliance", "Privacy-by-design review"],
            ["Low activation", "Improve onboarding and triggers"],
        ],
        "chart_title": "Probability / impact map",
        "chart_kind": "matrix",
        "chart_labels": ["Scope", "CAC", "Privacy", "Activation"],
        "chart_values": [(86, 92), (82, 74), (56, 88), (58, 70)],
        "conclusion": "The most effective mitigation across the entire portfolio is disciplined sequencing: fewer features, clearer positioning, and staged market entry.",
    },
    {
        "slug": "10-financial-calculations",
        "title": "Exercise 10. Financial Calculations",
        "subtitle": "ROI, break-even, and simplified NPV logic",
        "accent": "#4e7a71",
        "kpis": [("Investment", "€2.265M"), ("Net contribution", "€1.290M"), ("ROI", "56.9%")],
        "bullets": [
            "Simple ROI is calculated as net contribution divided by total investment.",
            "The project is negative in Year 1 and crosses break-even during Year 2.",
            "NPV remains sensitive to Year 3 execution and retention performance.",
            "This supports the case for lean scale and careful capital discipline.",
        ],
        "table_headers": ["Metric", "Value"],
        "table_rows": [
            ["3-year investment", "€2.265M"],
            ["3-year net contribution", "€1.290M"],
            ["Simple ROI", "56.9%"],
            ["Break-even", "During Year 2"],
        ],
        "chart_title": "Financial path",
        "chart_kind": "line",
        "chart_labels": ["Y1", "Y2", "Y3"],
        "chart_values": [-285, 445, 1130],
        "conclusion": "The calculations confirm that the concept is financially defendable as long as Sessei does not overinvest ahead of customer proof.",
    },
    {
        "slug": "11-adjustment-analysis",
        "title": "Exercise 11. Case Study Analysis, Version 2",
        "subtitle": "Recommended strategic adjustments based on early findings",
        "accent": "#d6a556",
        "kpis": [("Main adjustment", "Tighter MVP"), ("Messaging shift", "No crypto hype"), ("Focus", "CRM")],
        "bullets": [
            "Reduce non-essential AR complexity in the first release.",
            "Frame blockchain as a digital certificate of authenticity, not a speculative asset.",
            "Move more budget toward CRM and after-sales flows.",
            "Use AI-assisted development to improve speed without enlarging fixed payroll.",
        ],
        "table_headers": ["Adjustment", "Expected effect"],
        "table_rows": [
            ["Tighter MVP", "Lower delivery risk"],
            ["Authentication reframing", "Stronger luxury credibility"],
            ["More CRM investment", "Higher repeat purchase"],
            ["AI-first development", "Lower build cost"],
        ],
        "chart_title": "Expected impact of adjustments",
        "chart_kind": "bars",
        "chart_labels": ["MVP", "Messaging", "CRM", "AI build"],
        "chart_values": [82, 74, 88, 84],
        "conclusion": "The recommended adjustments all push in the same direction: less technology theater, more profitability and customer relevance.",
    },
    {
        "slug": "12-variance-analysis",
        "title": "Exercise 12. Variance Analysis Exercise",
        "subtitle": "Comparing planned versus actual spend",
        "accent": "#b85c38",
        "kpis": [("Marketing variance", "+€30k"), ("Product variance", "-€15k"), ("Legal variance", "+€13k")],
        "bullets": [
            "Marketing overspend is only acceptable if conversion or retention improves materially.",
            "Product underspend reflects productivity gains from AI-assisted development.",
            "Legal overspend is strategically justified because it protects brand trust.",
            "Variance analysis should trigger reallocation, not just reporting.",
        ],
        "table_headers": ["Category", "Variance"],
        "table_rows": [
            ["Marketing", "+€30k"],
            ["Product", "-€15k"],
            ["Legal", "+€13k"],
            ["Support", "-€6k"],
        ],
        "chart_title": "Planned vs actual variance",
        "chart_kind": "bars_signed",
        "chart_labels": ["Marketing", "Product", "Legal", "Support"],
        "chart_values": [30, -15, 13, -6],
        "conclusion": "The key managerial principle is to cut vanity overspend fast while preserving investment that genuinely supports retention or trust.",
    },
    {
        "slug": "13-financial-update-roleplay",
        "title": "Exercise 13. Financial Update Role-Play",
        "subtitle": "Executive-style budget update and recommendation",
        "accent": "#284b63",
        "kpis": [("Tone", "Executive"), ("Recommendation", "Keep MVP tight"), ("Decision", "Scale later")],
        "bullets": [
            "Marketing is above plan due to launch-content production, so CAC discipline must tighten.",
            "Product delivery is below plan because AI reduced delivery friction.",
            "Legal is above plan because multi-market privacy work required more depth.",
            "The recommendation is to prioritize CRM and France-market validation before US acceleration.",
        ],
        "table_headers": ["Executive topic", "Management message"],
        "table_rows": [
            ["Budget status", "Manageable, but needs tighter growth discipline"],
            ["Main overspend", "Marketing and legal"],
            ["Main efficiency gain", "Product delivery"],
            ["Recommended action", "Validate before scaling"],
        ],
        "chart_title": "Executive dashboard snapshot",
        "chart_kind": "bars",
        "chart_labels": ["Budget control", "Growth quality", "Trust", "Scale readiness"],
        "chart_values": [68, 56, 84, 61],
        "conclusion": "The role-play conclusion is clear: the project remains credible, but only if management keeps control over scope, CAC, and rollout timing.",
    },
]


def svg_bars(labels, values, accent):
    max_v = max(values) or 1
    bar_w = 60
    gap = 24
    left = 64
    base_y = 205
    chart_h = 130
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="560" height="250" viewBox="0 0 560 250">',
        '<rect width="560" height="250" rx="18" fill="#fbf8f2"/>',
        '<line x1="48" y1="205" x2="524" y2="205" stroke="#b8b1a7" stroke-width="2"/>',
    ]
    for i, (label, v) in enumerate(zip(labels, values)):
        x = left + i * (bar_w + gap)
        h = chart_h * (v / max_v)
        y = base_y - h
        parts.append(f'<rect x="{x}" y="{y:.1f}" width="{bar_w}" height="{h:.1f}" rx="12" fill="{accent}"/>')
        parts.append(f'<text x="{x + bar_w/2}" y="{y - 8:.1f}" text-anchor="middle" font-family="Arial" font-size="15" font-weight="700" fill="#1f2a2a">{html.escape(str(v))}</text>')
        parts.append(f'<text x="{x + bar_w/2}" y="232" text-anchor="middle" font-family="Arial" font-size="13" fill="#5f6a6a">{html.escape(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_bars_signed(labels, values, accent):
    max_v = max(abs(v) for v in values) or 1
    bar_w = 64
    gap = 20
    left = 62
    mid_y = 125
    chart_h = 82
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="560" height="250" viewBox="0 0 560 250">',
        '<rect width="560" height="250" rx="18" fill="#fbf8f2"/>',
        f'<line x1="48" y1="{mid_y}" x2="524" y2="{mid_y}" stroke="#b8b1a7" stroke-width="2"/>',
    ]
    for i, (label, v) in enumerate(zip(labels, values)):
        x = left + i * (bar_w + gap)
        h = chart_h * (abs(v) / max_v)
        if v >= 0:
            y = mid_y - h
            fill = accent
            value_y = y - 10
        else:
            y = mid_y
            fill = "#7f8c8d"
            value_y = y + h + 20
        parts.append(f'<rect x="{x}" y="{y:.1f}" width="{bar_w}" height="{h:.1f}" rx="10" fill="{fill}"/>')
        parts.append(f'<text x="{x + bar_w/2}" y="{value_y:.1f}" text-anchor="middle" font-family="Arial" font-size="15" font-weight="700" fill="#1f2a2a">{html.escape(str(v))}</text>')
        parts.append(f'<text x="{x + bar_w/2}" y="225" text-anchor="middle" font-family="Arial" font-size="13" fill="#5f6a6a">{html.escape(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_donut(labels, values, accent):
    colors = [accent, "#d6a556", "#4e7a71", "#b85c38"]
    total = sum(values) or 1
    cx, cy, r = 170, 170, 90
    import math
    start = -90
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="560" height="250" viewBox="0 0 560 250">',
        '<rect width="560" height="250" rx="18" fill="#fbf8f2"/>',
    ]
    for i, (label, val) in enumerate(zip(labels, values)):
        angle = 360 * val / total
        end = start + angle
        x1 = cx + r * math.cos(math.radians(start))
        y1 = cy + r * math.sin(math.radians(start))
        x2 = cx + r * math.cos(math.radians(end))
        y2 = cy + r * math.sin(math.radians(end))
        large = 1 if angle > 180 else 0
        parts.append(
            f'<path d="M {cx} {cy} L {x1:.2f} {y1:.2f} A {r} {r} 0 {large} 1 {x2:.2f} {y2:.2f} Z" fill="{colors[i % len(colors)]}"/>'
        )
        start = end
    parts.append('<circle cx="170" cy="170" r="48" fill="#fbf8f2"/>')
    for i, (label, val) in enumerate(zip(labels, values)):
        y = 80 + i * 34
        parts.append(f'<rect x="350" y="{y-15}" width="18" height="18" rx="4" fill="{colors[i % len(colors)]}"/>')
        parts.append(f'<text x="380" y="{y}" font-family="Arial" font-size="15" fill="#1f2a2a">{html.escape(label)}: {val}%</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_line(labels, values, accent):
    max_v = max(values)
    min_v = min(values)
    span = (max_v - min_v) or 1
    pts = []
    for i, v in enumerate(values):
        x = 90 + i * 150
        y = 190 - ((v - min_v) / span) * 110
        pts.append((x, y, v, labels[i]))
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="560" height="250" viewBox="0 0 560 250">',
        '<rect width="560" height="250" rx="18" fill="#fbf8f2"/>',
        '<line x1="56" y1="190" x2="520" y2="190" stroke="#b8b1a7" stroke-width="2"/>',
    ]
    path = " ".join([("M" if i == 0 else "L") + f" {x:.1f} {y:.1f}" for i, (x, y, _, _) in enumerate(pts)])
    parts.append(f'<path d="{path}" fill="none" stroke="{accent}" stroke-width="5"/>')
    for x, y, v, label in pts:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{accent}"/>')
        parts.append(f'<text x="{x:.1f}" y="{y-12:.1f}" text-anchor="middle" font-family="Arial" font-size="15" font-weight="700" fill="#1f2a2a">{v}</text>')
        parts.append(f'<text x="{x:.1f}" y="220" text-anchor="middle" font-family="Arial" font-size="13" fill="#5f6a6a">{html.escape(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_matrix(labels, values, accent):
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="560" height="250" viewBox="0 0 560 250">',
        '<rect width="560" height="250" rx="18" fill="#fbf8f2"/>',
        '<line x1="76" y1="200" x2="500" y2="200" stroke="#b8b1a7" stroke-width="2"/>',
        '<line x1="76" y1="200" x2="76" y2="50" stroke="#b8b1a7" stroke-width="2"/>',
        '<line x1="288" y1="50" x2="288" y2="200" stroke="#ddd6c8" stroke-dasharray="6 6"/>',
        '<line x1="76" y1="125" x2="500" y2="125" stroke="#ddd6c8" stroke-dasharray="6 6"/>',
        '<text x="500" y="228" text-anchor="end" font-family="Arial" font-size="13" fill="#5f6a6a">Cost</text>',
        '<text x="30" y="62" font-family="Arial" font-size="13" fill="#5f6a6a" transform="rotate(-90 30,62)">Impact</text>',
    ]
    fills = [accent, "#4e7a71", "#d6a556", "#b85c38"]
    for i, (label, (xv, yv)) in enumerate(zip(labels, values)):
        x = 76 + xv * 3.95
        y = 200 - yv * 1.35
        fill = fills[i % len(fills)]
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="12" fill="{fill}" opacity="0.95"/>')
        parts.append(f'<text x="{x+16:.1f}" y="{y+5:.1f}" font-family="Arial" font-size="13" fill="#1f2a2a">{html.escape(label)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def render_chart(ex):
    kind = ex["chart_kind"]
    if kind == "bars":
        return svg_bars(ex["chart_labels"], ex["chart_values"], ex["accent"])
    if kind == "bars_signed":
        return svg_bars_signed(ex["chart_labels"], ex["chart_values"], ex["accent"])
    if kind == "donut":
        return svg_donut(ex["chart_labels"], ex["chart_values"], ex["accent"])
    if kind == "line":
        return svg_line(ex["chart_labels"], ex["chart_values"], ex["accent"])
    if kind == "matrix":
        return svg_matrix(ex["chart_labels"], ex["chart_values"], ex["accent"])
    raise ValueError(kind)


def render_html(ex):
    metric_html = "".join(
        f'<div class="metric"><div class="value">{html.escape(v)}</div><div class="label">{html.escape(k)}</div></div>'
        for k, v in ex["kpis"]
    )
    bullet_html = "".join(f"<li>{html.escape(b)}</li>" for b in ex["bullets"])
    rows = "".join(
        f"<tr><td>{html.escape(r[0])}</td><td>{html.escape(r[1])}</td></tr>"
        for r in ex["table_rows"]
    )
    chart = render_chart(ex)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(ex["title"])}</title>
  <style>
    @page {{ size: A4 portrait; margin: 10mm; }}
    :root {{
      --accent: {ex["accent"]};
      --bg: #f4efe6;
      --paper: #fbf8f2;
      --ink: #1f2a2a;
      --muted: #5f6a6a;
      --line: #ddd5c7;
    }}
    html, body {{
      width: 100%;
      margin: 0;
      padding: 0;
      background: #ffffff;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      font-family: Georgia, "Times New Roman", serif;
      color: var(--ink);
    }}
    .page {{
      width: 100%;
      height: 275mm;
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 18px;
      padding: 15px 16px 12px;
      position: relative;
      overflow: hidden;
      page-break-inside: avoid;
    }}
    .page::before {{
      content: "";
      position: absolute;
      right: -80px;
      top: -60px;
      width: 220px;
      height: 220px;
      border-radius: 999px;
      background: radial-gradient(circle, rgba(0,0,0,.06), transparent 72%);
    }}
    .eyebrow {{
      font: 700 11px/1 Arial, Helvetica, sans-serif;
      letter-spacing: .16em;
      text-transform: uppercase;
      color: var(--muted);
      margin-bottom: 10px;
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: 24px;
      line-height: 1.08;
      max-width: 78%;
    }}
    .subtitle {{
      margin: 0 0 12px;
      font: 400 13px/1.35 Arial, Helvetica, sans-serif;
      color: var(--muted);
      max-width: 76%;
    }}
    .metrics {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      margin-bottom: 10px;
    }}
    .metric {{
      background: var(--accent);
      color: #fff;
      border-radius: 14px;
      padding: 10px 12px;
    }}
    .value {{
      font: 700 20px/1 Arial, Helvetica, sans-serif;
      margin-bottom: 4px;
    }}
    .label {{
      font: 400 11px/1.3 Arial, Helvetica, sans-serif;
      opacity: .88;
    }}
    .content {{
      display: grid;
      grid-template-columns: 1fr;
      gap: 8px;
      align-items: start;
    }}
    .card {{
      border: 1px solid var(--line);
      border-radius: 14px;
      padding: 10px 12px;
      background: rgba(255,255,255,.68);
    }}
    h2 {{
      margin: 0 0 8px;
      font: 700 14px/1.2 Arial, Helvetica, sans-serif;
      color: var(--accent);
    }}
    ul {{
      margin: 0;
      padding-left: 20px;
    }}
    li {{
      margin: 0 0 6px;
      font-size: 12.5px;
      line-height: 1.32;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font: 400 11px/1.25 Arial, Helvetica, sans-serif;
    }}
    th, td {{
      padding: 6px 5px;
      border-bottom: 1px solid var(--line);
      vertical-align: top;
      text-align: left;
      word-break: normal;
      overflow-wrap: break-word;
      hyphens: auto;
    }}
    th {{
      color: var(--muted);
      font-weight: 700;
      text-transform: none;
      font-size: 10px;
      letter-spacing: .02em;
    }}
    .chart-wrap {{
      border: 1px solid var(--line);
      border-radius: 14px;
      background: #fff;
      padding: 8px;
    }}
    .chart-title {{
      font: 700 12px/1.2 Arial, Helvetica, sans-serif;
      color: var(--accent);
      margin: 0 0 10px;
    }}
    .answer-panel {{
      border: 1px solid var(--line);
      border-radius: 14px;
      background: #fff;
      padding: 10px 12px;
    }}
    .conclusion {{
      font-size: 12.5px;
      line-height: 1.32;
      margin: 0;
    }}
    .footer {{
      display: flex;
      justify-content: space-between;
      margin-top: 8px;
      font: 700 10px/1 Arial, Helvetica, sans-serif;
      color: var(--muted);
      letter-spacing: .08em;
      text-transform: uppercase;
    }}
    @media print {{
      body {{
        background: #ffffff;
      }}
      .page {{
        border-radius: 0;
      }}
    }}
  </style>
</head>
<body>
  <main class="page">
    <div class="eyebrow">HEC Master 2 | Sessei Atelier Companion</div>
    <h1>{html.escape(ex["title"])}</h1>
    <p class="subtitle">{html.escape(ex["subtitle"])}</p>
    <section class="metrics">{metric_html}</section>
    <section class="content">
      <div class="answer-panel">
        <h2>Answer</h2>
        <ul>{bullet_html}</ul>
      </div>
      <div class="card">
        <h2>Structured Output</h2>
        <table>
          <colgroup>
            <col style="width: 34%">
            <col style="width: 66%">
          </colgroup>
          <thead><tr><th>{html.escape(ex["table_headers"][0])}</th><th>{html.escape(ex["table_headers"][1])}</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
      </div>
      <div class="card">
        <h2>{html.escape(ex["chart_title"])}</h2>
        <div class="chart-wrap">
          {chart}
        </div>
        <h2>Assessment takeaway</h2>
        <p class="conclusion">{html.escape(ex["conclusion"])}</p>
      </div>
    </section>
    <div class="footer"><span>International Product Launch &amp; Budget</span><span>{html.escape(ex["title"])}</span></div>
  </main>
</body>
</html>
"""


def main():
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    for idx, ex in enumerate(EXERCISES, start=1):
        filename = f"{idx:02d}-{ex['slug']}.html"
        (HTML_DIR / filename).write_text(render_html(ex), encoding="utf-8")


if __name__ == "__main__":
    main()
