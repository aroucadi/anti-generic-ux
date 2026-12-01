# Experience Architecture Specification
## Product: [Insert Product Name]
*Phase 1 Architecture Document — Anti-Generic UI/UX Manifesto*

---

## 1. Executive Vision & Human Context

### 1.1 The Human Behind the Screen
- **User Archetype & Context**: [Who is using this, in what environment, under what time pressure, and with what level of expertise?]
- **Current Emotional State**: [Are they stressed, rushed, exploring, focused, overwhelmed?]
- **The Core Job to Be Done**: [What is the true psychological and operational outcome they seek, stripped of feature jargon?]
- **Friction & Anxiety Points**: [Where do they typically hesitate, doubt the system, or experience cognitive fatigue in existing tools?]

### 1.2 Core Experience Tenet
> *"[State the single foundational philosophy guiding every interaction decision in this application.]"*

---

## 2. Customer Journey & Emotional Arc

```
Stage 1: Discovery & Arrival ──> Stage 2: Immediate Momentum ──> Stage 3: Deep Flow ──> Stage 4: Resolution & Celebration
```

- **Arrival & First Touch (0–30 Seconds)**:
  - Immediate value realization (no generic introductory walkthrough modals).
  - Ambient default state that feels alive rather than an empty placeholder.
- **Momentum Phase**:
  - The next logical action is obvious and requires zero menu-hunting.
  - Contextual inputs: tools reveal themselves only when the user expresses intent.
- **Deep Flow & Interaction**:
  - Zero cognitive context switching; actions occur in-place.
  - Data relationships are spatial and relational, not buried in pagination.
- **Resolution & Graceful Recovery**:
  - Reassuring confirmation of outcome.
  - Universal undo/revert capability; auto-persisted state.

---

## 3. Three Radically Divergent UX Concepts

*Do not propose 3 slight styling variations. Propose 3 fundamentally different interaction paradigms.*

### Concept A: [e.g., The Spatial Canvas]
- **Core Metaphor**: [e.g., Infinite canvas where nodes represent live streams and tools cluster contextually around active focus]
- **Navigation Paradigm**: [e.g., Zoom-based pan/zoom, spatial bookmarks, zero top/side navigation chrome]
- **Cognitive Ergonomics**: [Why this makes the task intuitive and effortless]
- **Tradeoffs & Risks**: [Learning curve, mobile density considerations]

### Concept B: [e.g., The Command-Driven Stream]
- **Core Metaphor**: [e.g., Ultra-dense keyboard-first command flow inspired by high-frequency trading terminals and code editors]
- **Navigation Paradigm**: [e.g., Global palette (`Cmd+K`), contextual quick-switchers, dynamic split panes]
- **Cognitive Ergonomics**: [Extreme velocity, zero mouse travel overhead]
- **Tradeoffs & Risks**: [Discoverability for casual users]

### Concept C: [e.g., The Modular Tactile Studio]
- **Core Metaphor**: [e.g., Physical hardware audio console with analog sliders, physical switches, modular rack bays]
- **Navigation Paradigm**: [e.g., Tactile bottom dock, collapsible drawers, direct surface manipulation]
- **Cognitive Ergonomics**: [High emotional satisfaction, clear cause-and-effect physical feedback]
- **Tradeoffs & Risks**: [Visual weight requires exquisite restraint to avoid clutter]

---

## 4. Google Stitch MCP Visual Prototyping

- **Stitch Project ID**: `projects/[Insert Project ID]`
- **Screens Generated**:
  - `Screen 1 (Concept A Baseline)`: `screens/[ID]` — [Brief description]
  - `Screen 2 (Variant - REIMAGINE)`: `screens/[ID]` — [Brief description of radical exploration]
  - `Screen 3 (Variant - Mobile Ergonomics)`: `screens/[ID]` — [Mobile screen layout]
- **Visual Insights from Exploration**:
  - [What worked visually in the Stitch screens?]
  - [What needs custom frontend refinement to surpass standard AI generation?]

---

## 5. Design Philosophy & Token Architecture

### 5.1 Typography Pairing
- **Display / Expressive Font**: `[e.g., Newsreader / Syne / Fraunces]` — [Purpose and tone]
- **Body & Functional Font**: `[e.g., Plus Jakarta Sans / Geist / Satoshi]` — [Readability at small sizes]
- **Technical & Telemetry Font**: `[e.g., JetBrains Mono / Space Mono]` — [Dense tabular readouts]

### 5.2 Color & Atmosphere Palette
| Token Name | Hex Value | Role & Psychology |
| :--- | :--- | :--- |
| `--surface-canvas` | `#080c14` | Deep mineral obsidian foundation; reduces eye strain |
| `--surface-elevated` | `#111827` | Subtle raised tier with 1px border glow |
| `--accent-primary` | `#10b981` | Bioluminescent emerald indicating active life/momentum |
| `--accent-secondary` | `#f59e0b` | Warm amber for warnings and focal attention |
| `--text-primary` | `#f8fafc` | High legibility crisp foreground |
| `--text-muted` | `#94a3b8` | Low-priority metadata and contextual hints |

- **Atmospheric Depth**: [Subtle radial backdrop glows, 12px glass backdrop filter, hairline borders (rgba(255,255,255,0.06))]

### 5.3 Motion & Interaction Choreography
- **Spring Curve**: `cubic-bezier(0.16, 1, 0.3, 1)` (High responsiveness, zero artificial bounce)
- **Micro-interactions**: 120ms–180ms hover/press feedback.
- **Layout Transitions**: Shared element transitions when expanding items; zero abrupt jumps.
- **Accessibility**: Instant opacity switch for `prefers-reduced-motion`.

---

## 6. Phase 1 Review & Approval Gate

> [!IMPORTANT]
> **User Feedback & Selection Required**:
> 1. Which concept (Concept A, B, or C) best captures your product's vision?
> 2. Are there specific elements from the other concepts you wish to synthesize?
> 3. Do the proposed visual identity tokens and typography match your brand aspiration?
>
> **Once approved, we immediately proceed to Phase 2: Design & Implementation.**
