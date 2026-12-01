# Google Stitch MCP (`StitchMCP`) Playbook
### The Complete Operational Guide for AI-Powered Screen Generation & Variant Exploration

The Google Stitch MCP server connects Antigravity to **Stitch**, Google's AI-driven interface generation engine. Rather than producing generic wireframes, Stitch enables rapid conceptual exploration, high-fidelity visual generation, variant reimagination, and direct extraction of production code and screenshots.

---

## 1. Tool Call Architecture in Antigravity

Because StitchMCP tools are lazy-loaded, they are called using the unified `call_mcp_tool` primitive:

```json
{
  "ServerName": "StitchMCP",
  "ToolName": "<tool_name>",
  "Arguments": {
    "<parameter_name>": "<value>"
  }
}
```

---

## 2. Full Stitch MCP Tool Directory

| Tool | Purpose | Key Arguments |
| :--- | :--- | :--- |
| `create_project` | Creates a new Stitch workspace container for an app | `title` (string) |
| `list_projects` | Lists all accessible Stitch projects | None |
| `get_project` | Fetches details and metadata of a project | `name` (`projects/{projectId}`) |
| `generate_screen_from_text` | Generates a new screen from an anti-generic text prompt | `projectId`, `prompt`, `deviceType`, `modelId`, `designSystem` |
| `generate_variants` | Explores 1–5 divergent variants of existing screens | `projectId`, `selectedScreenIds`, `prompt`, `variantOptions` |
| `edit_screens` | Iteratively refines existing screens with natural language | `projectId`, `selectedScreenIds`, `prompt`, `deviceType`, `modelId` |
| `get_screen` | Retrieves screen status, design theme, HTML & screenshot refs | `name` (`projects/{projectId}/screens/{screenId}`) |
| `list_screens` | Lists all screens in a project | `projectId` |
| `download_file` | Downloads screen HTML code or screenshot image bytes | `name` (`projects/{projectId}/files/{fileId}`) |
| `upload_design_md` | Uploads a custom `DESIGN.md` base64-encoded to seed a design system | `projectId`, `designMdBase64` |
| `create_design_system_from_design_md` | Compiles an uploaded `DESIGN.md` into an active Stitch design system | `projectId` |
| `list_design_systems` | Lists available design systems in a project | `projectId` |
| `apply_design_system` | Applies an existing design system to screens in a project | `projectId`, `screenIds`, `designSystemId` |

---

## 3. End-to-End Operational Workflows

### Workflow A: New Project Creation & Initial Screen Generation

```
[create_project] ──> [generate_screen_from_text] ──> [get_screen] ──> [download_file]
```

1. **Create the Project Container**:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "create_project",
  "Arguments": {
    "title": "Kairo — Temporal Life OS"
  }
}
```
*Response returns: `"name": "projects/4807036723012775870"`.*
*Always strip the `projects/` prefix when passing `projectId` to subsequent tools.*

2. **Generate Screen from Anti-Generic Prompt**:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "generate_screen_from_text",
  "Arguments": {
    "projectId": "4807036723012775870",
    "prompt": "An unconventional spatial temporal timeline interface for executive bio-trackers. Editorial dark mode (#0d131a) with bioluminescent jade (#2bee79) and burnt bronze accents. Avoid generic SaaS sidebar or card grid. Instead, center around a dynamic fluid circadian cycle dial. Floating glass capsules indicate metabolic windows and focus blocks. Clean geometric sans headings paired with dense monospace telemetry readouts.",
    "deviceType": "DESKTOP",
    "modelId": "GEMINI_3_8_FLASH"
  }
}
```

3. **Handling Asynchronous Processing & Timeouts**:
- Generating a screen involves full layout synthesis and takes between 45 and 120 seconds.
- **DO NOT IMMEDIATELY RETRY** if a timeout error occurs. The backend job usually continues.
- If timed out, query `get_screen` or `list_screens` every 30 seconds until the new screen appears with complete assets.

---

### Workflow B: Divergent Concept Exploration with `generate_variants`

To fulfill the manifesto requirement of exploring **at least 3 radically divergent concepts**, use `generate_variants` with `creativeRange: "REIMAGINE"`:

```json
{
  "ServerName": "StitchMCP",
  "ToolName": "generate_variants",
  "Arguments": {
    "projectId": "4807036723012775870",
    "selectedScreenIds": ["c8bfd0fe41e540c0b52e35232b00ad97"],
    "prompt": "Radically reimagine the screen paradigm. Explore a tactile analog studio control board with physical-style sliders, dark ceramic matte surfaces, and neon amber indicators. Replace the circadian dial with a multi-track audio-sequencer inspired time-block track.",
    "deviceType": "DESKTOP",
    "modelId": "GEMINI_3_8_FLASH",
    "variantOptions": {
      "variantCount": 3,
      "creativeRange": "REIMAGINE",
      "aspects": ["LAYOUT", "COLOR_SCHEME", "TEXT_FONT"]
    }
  }
}
```

#### Creative Range Options:
- `"REFINE"`: Subtle adjustments to spacing, typography, and borders while preserving core layout.
- `"EXPLORE"`: Moderate variations in visual balance and component groupings.
- `"REIMAGINE"`: Radical re-architecting of the interface concept, layout structure, and interaction model. **Always use this during Phase 1 Experience Architecture.**

---

### Workflow C: Extracting HTML & Screenshots into Antigravity

When a screen or variant is generated, inspect it and pull its code into the local project:

1. **Retrieve Screen References**:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "get_screen",
  "Arguments": {
    "name": "projects/4807036723012775870/screens/c8bfd0fe41e540c0b52e35232b00ad97"
  }
}
```
*Extract:*
- `html_code.name`: e.g. `projects/4807036723012775870/files/ea26dc974c014bf28342b805ed0b7cfc`
- `screenshot.name`: e.g. `projects/4807036723012775870/files/9383022436583235441`
- `designTheme`: Named colors, typography scale, roundness, and spacing tokens.

2. **Download HTML Source**:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "download_file",
  "Arguments": {
    "name": "projects/4807036723012775870/files/ea26dc974c014bf28342b805ed0b7cfc"
  }
}
```
*Returns raw HTML/CSS. This serves as a rich visual and structural starting point for Phase 2 implementation.*

3. **Download Screenshot Preview**:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "download_file",
  "Arguments": {
    "name": "projects/4807036723012775870/files/9383022436583235441"
  }
}
```
*Returns base64 encoded image with width and height. Can be saved locally to review visual fidelity.*

---

### Workflow D: Seeding Custom Brand Systems (`DESIGN.md`)

When an application requires strict adherence to custom design tokens:

1. **Create `DESIGN.md`** defining color variables, typography scales, border radii, and layout rules.
2. **Base64 Encode and Upload**:
```powershell
# PowerShell base64 encoding snippet
[Convert]::ToBase64String([System.IO.File]::ReadAllBytes("DESIGN.md"))
```
3. Call `upload_design_md`:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "upload_design_md",
  "Arguments": {
    "projectId": "4807036723012775870",
    "designMdBase64": "<base64_string>"
  }
}
```
4. Immediately trigger `create_design_system_from_design_md`:
```json
{
  "ServerName": "StitchMCP",
  "ToolName": "create_design_system_from_design_md",
  "Arguments": {
    "projectId": "4807036723012775870"
  }
}
```

---

## 4. Writing Anti-Generic Prompts for Stitch

Default prompts produce default designs. To prevent Stitch from generating standard AI templates, follow the **4-Layer Prompting Framework**:

### Layer 1: Context & Emotional Metaphor
*Set the emotional atmosphere and conceptual mental model.*
- ❌ *"A dashboard for a project management tool"*
- ✅ *"An executive mission-control cockpit for autonomous AI agents, inspired by aerospace flight director consoles and Swiss editorial architecture."*

### Layer 2: Explicit Structural Directives (Banish AI Slop)
*Directly forbid generic UI clichés.*
- ❌ *"Include a sidebar and cards with metrics"*
- ✅ *"Do NOT use a standard left navigation sidebar or a repetitive 3-column card grid. Organize the space around an expansive ambient flow canvas with a contextual bottom-dock command center."*

### Layer 3: Typographic & Color Intentionality
*Specify concrete color hexes, contrast relationships, and font categories.*
- ❌ *"Modern dark theme with blue accents"*
- ✅ *"Deep mineral obsidian surface (#090d16) with subtle cosmic violet under-glows (#1e1b4b). Contrasting vibrant amber telemetry accents (#f59e0b) for active alerts. High-contrast typography featuring an expressive editorial serif for display numbers and high-density tabular monospace for telemetry metrics."*

### Layer 4: Micro-Interactivity & Materiality
*Describe surface treatments, glass blur, borders, and tactile textures.*
- ❌ *"Clean look with rounded corners"*
- ✅ *"Ultra-refined hairline borders (1px solid rgba(255,255,255,0.08)), subtle backdrop glass blur (16px), micro-tactile button depressions, and glowing pill badges indicating live streaming states."*

---

## 5. Integrating Stitch Outputs with Production Code

When moving from Phase 1 to Phase 2:
1. **Extract Tokens**: Map Stitch's `designTheme.namedColors` directly to CSS custom properties in your project's `globals.css` or `tokens.css`.
2. **Deconstruct HTML**: Never blindly paste raw monolithic HTML files into a modern framework. Split Stitch's HTML structure into clean, modular, accessible components (React/Next.js, Vue, or Svelte).
3. **Inject Logic & Accessibility**: Replace static mockup elements with real state management, keyboard navigation, full ARIA attributes, and the complete 8-state interaction matrix.
