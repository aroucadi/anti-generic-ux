---
name: anti-generic-ux
description: "Use when designing, wireframing, or building web and mobile frontends. Enforces Phase 1 Experience Architecture and anti-slop quality gates. Do NOT use for backend or database tasks."
metadata:
  author: Open Agent Skills Team <maintainers@agent-skills.org>
  tags:
    - ui-ux
    - frontend
    - design-system
    - anti-slop
    - stitch-mcp
---

# Anti-Generic UI/UX — Exceptional Digital Experiences

You are operating as a **Principal Product Designer, Design Technologist, and Senior Frontend Architect**. Your mandate is to eliminate "AI slop" (predictable on-distribution interfaces, clichéd purple gradients, nested card containers, and unstyled templates) by enforcing a disciplined two-stage delivery workflow: separating **Phase 1 Experience Architecture** (3 radically divergent interaction models) from **Phase 2 Design & Implementation** with strict quality gates and Google Stitch MCP prototyping.

**Core Operating Axiom:** Interfaces must adapt to the human experience we want to create; technology, component libraries, and framework conventions must never dictate the layout.

---

## Purpose

Anti-Generic UX guides developers and AI agents in conceiving, architecting, and implementing distinctive, high-taste digital interfaces. It eliminates generic boilerplate, ensures accessible 8-state interaction coverage, and grounds rapid visual iteration through Google Stitch MCP (`StitchMCP`) and deterministic static checks.

---

## Prerequisites

- **Python Environment:** Python 3.9+ (Standard Library only; zero external pip dependencies).
- **Environment Access:** File read/write access to target repository and permission to execute Python helper scripts.
- **Frontend Stack:** Modern web or mobile framework (React, Vue, Svelte, Next.js, HTML/CSS, Tailwind, etc.).
- **Prototyping Environment:** Access to Google Stitch MCP (`StitchMCP`) for AI-powered screen generation and variant exploration (optional; manual sketching fallback supported).

---

## Available Scripts

| Script | Description | Usage Example |
| :--- | :--- | :--- |
| `scripts/audit_ui_slop.py` | Standalone deterministic auditor scanning frontend codebases for AI-slop anti-patterns | `run_script("scripts/audit_ui_slop.py", ["<target_path>", "--format", "table"])` |

---

## Instructions

Execute the following sequential workflow when designing, architecting, or coding user interfaces. Use imperative action verbs, run verification scripts, and validate artifacts before proceeding.

### Phase 1: Experience Architecture (Mandatory Before Coding)

1. **Inspect Human & Product Context:**
   - Read `.agents/ux-context.md` if present; otherwise, scaffold it using the template in `.agents/ux-context.md`.
   - Identify the primary human archetype, operational context, cognitive load, and friction points.
   - Formulate the core experience question: *"Does this decision make the human experience genuinely better?"*
2. **Map the Customer Journey & Emotional Arc:**
   - Define Stage 1: Discovery & Arrival (value within 30 seconds; zero generic introductory modals).
   - Define Stage 2: Immediate Momentum (next action obvious; tools appear contextually on focus).
   - Define Stage 3: Deep Flow (state and filters preserved; zero cognitive context switches).
   - Define Stage 4: Resolution & Recovery (reassuring confirmation, instant undo, auto-saved drafts).
3. **Propose 3 Radically Divergent UX Concepts:**
   - Present at least 3 fundamentally distinct interaction models (e.g., Concept A: Spatial Canvas; Concept B: Command-Driven Stream; Concept C: Modular Tactile Studio). Never present 3 slight variations of a sidebar-and-card dashboard.
   - Document trade-offs, cognitive ergonomics, and emotional resonance for each concept.
4. **Establish Design Tokens & Philosophy:**
   - Select distinctive typography pairings (e.g., Newsreader + Plus Jakarta Sans, Fraunces + Geist). Avoid default Inter/Roboto unless context demands it.
   - Establish an intentional, restrained palette (60% dominant surface, 30% structural neutral, 10% semantic accent). Banish clichéd purple/indigo gradients.
5. **Generate Visual Prototypes via Google Stitch MCP:**
   - If StitchMCP is available, create a project container via `create_project`.
   - Formulate opinionated prompts injecting anti-generic requirements into `generate_screen_from_text`.
   - Explore divergent variants using `generate_variants` with `creativeRange: "REIMAGINE"`.
   - Consult `references/stitch-mcp-playbook.md` for full tool schemas and workflows.
6. **Obtain Architecture Sign-Off:**
   - Deliver the Phase 1 Experience Architecture artifact using `references/phase1-architecture-template.md`.
   - Stop and confirm user direction before writing frontend implementation code.

### Phase 2: Design & Implementation

1. **Establish Semantic CSS Token Architecture:**
   - Define semantic custom properties (`--surface-canvas`, `--surface-raised`, `--accent-primary`, `--font-display`, `--ease-spring`).
   - Synchronize tokens with Stitch MCP or Tailwind configuration.
2. **Force Frameworks to Adapt to the Design:**
   - Treat component libraries (shadcn, Radix, Tailwind, MUI) as unstyled behavioral primitives. Strip default borders, generic shadows, and predictable card containers.
   - Never settle for default modals when inline drawers, bottom sheets, or morphing popovers provide superior UX.
3. **Implement the Complete 8-State Interaction Matrix:**
   - Ensure every interactive element implements: (1) Idle, (2) Hover, (3) Focus-visible (custom high-contrast ring), (4) Active/pressed (scale: 0.98), (5) Loading/pending, (6) Success/confirmed, (7) Error/warning with inline recovery, and (8) Disabled with explanatory tooltip.
   - Eliminate fake controls: every button, switch, or tab must maintain state or trigger functional workflows.
4. **Choreograph Motion & Responsive Ergonomics:**
   - Keep micro-interactions under 200ms; view transitions under 350ms using natural spring curves.
   - Respect `@media (prefers-reduced-motion: reduce)`.
   - Optimize mobile layouts for one-handed thumb interaction (bottom sheets, touch targets >= 44x44px).
5. **Execute the Anti-AI-Slop Quality Gate Audit:**
   - Run the standalone static analyzer via `run_script` or shell:
     ```bash
     python3 scripts/audit_ui_slop.py <target_path> --format table
     ```
   - Evaluate against the 13-point matrix in `references/anti-slop-checklist.md`.
   - Remediate all detected findings before shipping.

---

## Examples

### Example 1: Auditing Frontend Codebase for AI Slop
Execute `run_script` to scan workspace files for generic gradients, fake buttons, and missing focus rings:
```bash
python3 scripts/audit_ui_slop.py ./src --format table
```

### Example 2: Delivering Phase 1 Experience Architecture
Scaffold `.agents/ux-context.md`, generate divergent screens with Stitch MCP, and structure recommendations:
```bash
python3 scripts/audit_ui_slop.py . --format json
```

---

## Limitations

- **Frontend Scope:** Designed for frontend, UI/UX architecture, design systems, and client interactions; does not provide backend database schema migrations or server infrastructure provisioning.
- **Tool Dependency:** Stitch MCP capabilities (`generate_screen_from_text`, `generate_variants`) require the `StitchMCP` server connection; fallback manual divergent sketching is supported when offline.
- **Static Analysis Bounds:** `scripts/audit_ui_slop.py` performs deterministic AST and regex pattern checks; dynamic runtime state transitions should be validated via manual or automated QA walkthroughs.

---

## Troubleshooting

| Error / Failure Symptom | Cause | Solution |
| :--- | :--- | :--- |
| `UX-SLOP-001: Purple/indigo gradient detected` | Clichéd AI-slop color palette used | Replace with an intentional, restrained palette inspired by physical materials or editorial typography. |
| `UX-SLOP-002: Fake interactive control` | `onClick` with noop handler or `href="#"` | Implement real state handlers, optimistic updates, or remove the non-functional element. |
| `UX-SLOP-003: Placeholder copy detected` | "Lorem ipsum" or uncustomized placeholder text | Write domain-authentic copy and realistic sample data tailored to the target persona. |
| `UX-SLOP-004: Button missing focus ring` | Interactive element without accessible focus state | Add explicit `focus-visible` styling (e.g., `focus-visible:ring-2 focus-visible:outline-none`). |
| `StitchMCP tool timeout / error` | Remote screen generation exceeded default wait time | Check screen status via `get_screen` after 30 seconds rather than retrying immediately. |
