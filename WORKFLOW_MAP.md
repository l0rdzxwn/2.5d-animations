# Production Workflow Map

High-level gated workflow para sa Tagalog 2.5D animated storytelling + edutainment videos. Ang detalye ng bawat step ay nasa `DOCS/02_PIPELINE_WORKFLOW.md`.

```mermaid
flowchart LR
    A["Topic + reuse check<br/>(DOCS/09_ASSET_LIBRARY)"] --> B{"User approves<br/>concept?"}
    B -- No --> A
    B -- Yes --> C["Research real facts<br/>(SOURCES.md)"]
    C --> D["Write Tagalog script<br/>(script_check.py PASS)"]
    D --> E{"User approves<br/>script?"}
    E -- No --> D
    E -- Yes --> F["User records VO<br/>(MAIN/PRODUCTION/VO)"]
    F --> G{"vo_check.py PASS?"}
    G -- No --> F
    G -- Yes --> H["Whisper TL align + vo_onsets<br/>(VO wins over script)"]
    H --> I["Shot + Infographic List<br/>CHECKPOINT 1"]
    I --> J["2D Characters + 2.5D Sets<br/>+ Overlays (CHECKPOINT 2)"]
    J --> K["Storyboard contact sheet<br/>(before animating)"]
    K --> L["Animate + Camera + Overlays<br/>+ Whip-pans (2-5s rhythm)"]
    L --> M["SFX + Ducked BGM + -16 LUFS<br/>(sfx_mix.py)"]
    M --> N["Preview + motion_check<br/>+ contact_sheet (CHECKPOINT 3)"]
    N --> O{"User approves<br/>preview?"}
    O -- Fixes --> L
    O -- Yes --> P["Final Render + Captions<br/>+ Thumbnail + Sources"]
    P --> Q["QA + Deliver + Move USED<br/>CHECKPOINT 4"]
    Q --> R["Cleanup + Log Lessons"]
```

## Single sources of truth
- **Status & approvals:** `VIDEOS/NNN_Name/PROJECT_SPEC.md`
- **Task links:** `VIDEOS/NNN_Name/TASK_HUB.md`
- **Acceptance rules:** `MAIN/PRODUCTION/Final CheckList/FINAL_CHECKLIST.md` (Part A)
- **Facts & citations:** `VIDEOS/NNN_Name/SOURCES.md`
- **Shared assets:** `DOCS/09_ASSET_LIBRARY.md`
