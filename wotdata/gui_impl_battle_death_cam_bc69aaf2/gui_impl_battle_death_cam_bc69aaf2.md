# gui.impl.battle.death_cam runtime API

- Module: gui.impl.battle.death_cam
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:32Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### gui.impl.battle.death_cam

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "death_cam_hud_view", 
    "death_cam_ui_view", 
    "marker_view"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.battle.death_cam — IMPORTS → gui.impl.battle.death_cam.death_cam_hud_view (Runtime module namespace reference)
- gui.impl.battle.death_cam — IMPORTS → gui.impl.battle.death_cam.death_cam_ui_view (Runtime module namespace reference)
- gui.impl.battle.death_cam — IMPORTS → gui.impl.battle.death_cam.marker_view (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:32Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 3 relationships.
