> Worked example extracted from baseline native skill §3 Step 1 (LDSM/LDSG blueprint queries).

### Step 1: Query the Design System Blueprints First
Before writing any Nordcraft patch, query the design system's canonical token & box-model files. For **LINE Design System (`line-design-system`)**:
```bash
# List all 34 canonical component blueprints
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --blueprint list

# Inspect exact sizes, paddings, radii, and state colors for a component
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --blueprint boxButton
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --blueprint popup

# Compute LDSM HSV pressed state or LDSG opacity state for any hex color
python3 ~/.agents/skills/line-design-system/scripts/query_lds.py --hsv-state "#06C755"
```

