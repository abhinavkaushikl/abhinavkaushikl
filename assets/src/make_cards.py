#!/usr/bin/env python3
"""Dark project-card SVGs for the profile README (one per repo).
Run `python3 make_cards.py [outdir]`. Colors for the first seven repos match
the planets in the banner."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgtext import Font, GlyphSheet
from make_banner import DARK, FONT_FILES

CARDS = [
    ("Agent_eval_harness_engine", "#6fa8dc", "EvalLoop, an autonomous evaluation harness. It picks techniques from a registry of 73 and reports only what the evidence supports."),
    ("Data_scientist_Workflows", "#c98bb0", "A Claude Code plugin marketplace that takes a client's vague problem through screening, formulation, data connection and modelling."),
    ("vulnearability_security_agents", "#ffb000", "Website security and performance assessment driven by a 144-control rule pack, with honest coverage: 25 controls are fully automatable."),
    ("JPMorganFraudML", "#c23b4b", "Bank-transaction fraud detection on 200,000 rows. RandomForest reaches 0.9959 ROC-AUC, plus a RAG explainer for flagged cases."),
    ("Thinking_tree_Portal-", "#6fe3d6", "An AI teaching-assistant API that builds structured courses on any topic at three levels (FastAPI, LangGraph, Groq, Redis)."),
    ("RFP_agents", "#7b8cff", "Supervisor-routed agents for RFP work, split across fast, frontier and retrieval tiers."),
    ("Servicenow_ticketing_tool", "#35c782", "An ITSM SLA-breach feature pipeline over 50,000 tickets, 20% of which breached."),
    ("evalforge", "#ff8fab", "Turns production-style LLM conversation logs into versioned evaluation datasets: PII redaction, clustering, local-LLM labelling and a human review queue. Runs fully local on Ollama and Postgres."),
    ("ATS_resume_automation", "#b8f27b", "Paste a job description, get a tailored resume and cover letter as PDF and LaTeX. The model only proposes additions and never rewrites your base resume."),
    ("finetuning_implementaion", "#ffd479", "Notebooks on fine-tuning LLMs (Phi-2, TinyLlama) with PEFT, LoRA and QLoRA."),
]
W, H, PAD = 480, 150, 22
MAXW = W - 2 * PAD


def wrap(font, text, size, gs):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        _, tw = gs.text(font, trial, size, 0, 0)
        if tw > MAXW and cur:
            lines.append(cur); cur = w
        else:
            cur = trial
    lines.append(cur)
    return lines


def build(name, col, desc):
    p = DARK
    gs = GlyphSheet()
    f = {k: Font(v, f"c-{name}-{k}") for k, v in FONT_FILES.items()}
    o = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" role="img" aria-label="{name}">']
    o.append(f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg0"]}"/></linearGradient></defs>')
    o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="url(#g)" stroke="{col}" stroke-opacity="0.45"/>')
    o.append(f'<circle cx="{PAD+6}" cy="{PAD+4}" r="11" fill="{col}" opacity="0.2"/><circle cx="{PAD+6}" cy="{PAD+4}" r="6" fill="{col}"/>')
    t, _ = gs.text(f["mono_b"], name, 15, PAD + 22, PAD + 9, attrs=f'fill="{col}"')
    o.append(t)
    y = PAD + 40
    for line in wrap(f["mono"], desc, 12, gs)[:5]:
        t, _ = gs.text(f["mono"], line, 12, PAD, y, attrs=f'fill="{p["sub"]}"')
        o.append(t); y += 19
    o.insert(1, f"<defs>{gs.defs_xml()}</defs>")
    o.append("</svg>")
    return "".join(o)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for name, col, desc in CARDS:
        open(os.path.join(out, f"card-{name}.svg"), "w").write(build(name, col, desc))
    print(len(CARDS), "cards")
