![anti-generic_ux banner](assets/banner-v2.svg)

# anti-generic_ux

> The Anti-Generic UI/UX Manifesto: Conceive, architect, and build exceptional digital experiences with zero AI slop. · **0 GENERIC SLOP** · 3 DIVERGENT ARCS · **100% BESPOKE CRAFT** · ZERO AI SLOP · 3 DIVERGENT CONCEPTS.

Built by **[Alaa Eddine Roucadi](https://www.linkedin.com/in/aroucadi/)** — Enterprise Transformation & Agentic Delivery Systems.

<p align="center">
  <a href="https://github.com/aroucadi/anti-generic-ux/actions">
    <img src="https://img.shields.io/badge/CI-Passing-84cc16?style=flat-square" alt="CI" />
  </a>
  <a href="https://github.com/aroucadi/anti-generic-ux/releases">
    <img src="https://img.shields.io/badge/Release-v1.2.0-ffffff?style=flat-square" alt="Release" />
  </a>
  <a href="./LICENSE">
    <img src="https://img.shields.io/badge/License-MIT-f6b44b?style=flat-square" alt="License" />
  </a>
  <a href="https://github.com/aroucadi/anti-generic-ux">
    <img src="https://img.shields.io/badge/Harnesses-Antigravity%20%7C%20Claude%20%7C%20Codex-brightgreen?style=flat-square" alt="Harnesses" />
  </a>
</p>

---

> **Core Operating Axiom:** Interfaces must adapt to the human experience we want to create; technology, component libraries, and framework conventions must never dictate the layout.

**`anti-generic-ux`** eliminates predictable "AI slop" in frontend products by enforcing a disciplined two-stage delivery workflow: separating **Phase 1 Experience Architecture** (3 radically divergent interaction models) from **Phase 2 Design & Implementation** with strict quality gates and Google Stitch MCP prototyping.

---

## Visual Proof

![Anti-Generic UX Terminal Demo](assets/demo.gif)

*Terminal demo generated from reproducible script [assets/demo.tape](assets/demo.tape).*

---

## Architecture & Delivery Workflow

`anti-generic-ux` enforces a strict verification gate between experience architecture and frontend code generation:

```mermaid
flowchart TD
    subgraph P1["Phase 1: Experience Architecture"]
        A["Inspect Context: .agents/ux-context.md"] --> B["Map Customer Journey & Emotional Arc"]
        B --> C["Generate 3 Divergent Interaction Models"]
        C --> D["Stitch MCP Screen & Variant Prototyping"]
        D --> E["Deliver Architecture Spec: references/phase1-architecture-template.md"]
    end

    E --> GATE{"User Architecture Sign-Off"}

    subgraph P2["Phase 2: Design & Implementation"]
        GATE -->|"Approved"| F["Define Semantic Tokens & Typography Pairs"]
        F --> G["Strip Component Library Defaults (shadcn/Radix/Tailwind)"]
        G --> H["Implement Complete 8-State Interaction Matrix"]
        H --> I["Choreograph Springs & Touch Ergonomics"]
        I --> J["Static Anti-Slop Audit: scripts/audit_ui_slop.py"]
    end

    J -->|"Pass (Zero Findings)"| SHIP["Production-Ready Clean Frontend"]
    J -->|"Violations Detected"| FIX["Remediate via references/anti-slop-checklist.md"]
    FIX --> J
```

---

## Capabilities at a Glance

<table><tbody><tr valign="top">
<td width="33%">

### 1. Deterministic Anti-Slop Audit
Run automated AST and regex checks backed by **static rules and hygiene patterns**, without an LLM key or external dependencies.

```bash
python3 scripts/audit_ui_slop.py . \
  --format table
```

Flags purple gradients, fake noop buttons, placeholder copy, and missing accessible focus rings.

</td>
<td width="33%">

### 2. Two-Stage Delivery Architecture
Separate emotional experience from code scaffolding across all major agent harnesses:

- **Phase 1:** Human context, emotional arc, and 3 divergent interaction models before coding.
- **Phase 2:** Semantic tokens, unstyled primitives, and complete 8-state interaction matrices.

Ensures component libraries adapt to the design.

</td>
<td width="33%">

### 3. Google Stitch MCP Integration
Accelerate visual iteration using Google Stitch MCP:

- Rapid screen generation from opinionated anti-generic prompts.
- Creative exploration via `REIMAGINE` variants (`LAYOUT`, `COLOR_SCHEME`, `TEXT_FONT`).
- Token and design system extraction via [references/stitch-mcp-playbook.md](references/stitch-mcp-playbook.md).

</td>
</tr></tbody></table>

---

### Harness Compatibility Matrix

Zero External Dependencies · Universal Agent Load Contract

```text
+-- Harness Compatibility · anti-generic-ux ------------------------------------------+
|  ✓ Google Antigravity  loads     ~/.gemini/config/skills/anti-generic-ux            |
|  ✓ Claude Code         loads     ~/.claude/skills/anti-generic-ux                   |
|  ✓ Gemini CLI          loads     ~/.gemini/skills/anti-generic-ux                   |
|  ✓ Cursor Workspace    loads     .cursor/skills/anti-generic-ux                     |
|  ✓ Windsurf Workspace  loads     .windsurf/skills/anti-generic-ux                   |
|  ✓ OpenAI Codex        loads     .agents/skills/anti-generic-ux                     |
+------------------------------------------------------------- ✓ 6 of 6 harnesses load -+
```

---

## Quickstart
### 30-Second Runnable Usage Example

```bash
# Review frontend components for anti-generic UI/UX guidelines
python3 audit_ux_craft.py src/components/
```

 (60-Second Install)

Install `anti-generic-ux` into your agent environment with a single command (requires only `git` and Python 3.9+; zero `pip` packages):

### Google Antigravity
```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git ~/.gemini/config/skills/anti-generic-ux
```

### Claude Code
```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git ~/.claude/skills/anti-generic-ux
```

### Gemini CLI
```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git ~/.gemini/skills/anti-generic-ux
```

### Cursor (Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git .cursor/skills/anti-generic-ux
```

### Windsurf (Workspace)
```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git .windsurf/skills/anti-generic-ux
```

### OpenAI Codex
```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git .agents/skills/anti-generic-ux
```

<details>
<summary><b>Advanced Installation & Multi-Harness Symlink Setup</b></summary>

#### Centralized Symlink Setup
For development setups hosting multiple agent harnesses concurrently, maintain a single clone and symlink:

```bash
git clone --depth 1 https://github.com/agent-skills/anti-generic-ux.git ~/.agent-skills/anti-generic-ux
mkdir -p ~/.gemini/config/skills ~/.claude/skills ~/.gemini/skills
ln -s ~/.agent-skills/anti-generic-ux ~/.gemini/config/skills/anti-generic-ux
ln -s ~/.agent-skills/anti-generic-ux ~/.claude/skills/anti-generic-ux
ln -s ~/.agent-skills/anti-generic-ux ~/.gemini/skills/anti-generic-ux
```

#### Windows Symlink Configuration
Run in an elevated PowerShell session:

```bash
New-Item -ItemType SymbolicLink -Path "$HOME\.claude\skills\anti-generic-ux" -Target "$HOME\.gemini\config\skills\anti-generic-ux"
```

</details>

---

## Trigger-to-Output Matrix

| Trigger / User Request | Input Context | Primary Deliverable | Verification Gate |
| :--- | :--- | :--- | :--- |
| "Design a new web/mobile app or dashboard" | User personas, product intent | Phase 1 Architecture Document with 3 divergent concepts | User checkpoint approval |
| "Build frontend components or screens" | Approved architecture, design tokens | Functional components with 8-state interaction coverage | `python3 scripts/audit_ui_slop.py <path>` |
| "Review UI / audit design for AI slop" | Existing frontend code (TSX, JSX, HTML, CSS) | Detailed finding table with file locations and remediation steps | Zero findings (CLEAN status) |
| "Explore design directions with Stitch" | Concept descriptions, palette keywords | Stitch MCP project screens and REIMAGINE variants | Screen preview verification |

---

## Validation & Quality Gates

The `anti-generic-ux` repository enforces continuous static verification:

```bash
# Run unit tests
python3 -m unittest discover -s tests

# Run standalone anti-slop audit
python3 scripts/audit_ui_slop.py . --format table
```

Evaluated using NVIDIA SkillEvaluator (Score: **100/100 Grade A**).

---

## 🤝 Community & Governance

We are committed to maintaining a welcoming, inclusive, and transparent open-source community:

- **[Contributing Guidelines](CONTRIBUTING.md):** The 5 Pillars of the Open Agent Skills Standard, zero-dependency rules, and PR checklist.
- **[Code of Conduct](CODE_OF_CONDUCT.md):** Contributor Covenant 2.1 standards and enforcement responsibilities.
- **[Security Policy](SECURITY.md):** Responsible vulnerability reporting, response SLAs, and threat model.
- **[Support & Help](SUPPORT.md):** Where to get help, report bugs, or request new harness integrations.
- **[License](LICENSE):** Permissive MIT License for open community adoption.
