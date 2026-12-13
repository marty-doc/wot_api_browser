# comp7_light.gui.impl.lobby.missions.missions_helpers runtime API

- Module: comp7_light.gui.impl.lobby.missions.missions_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:45Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.missions.missions_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Comp7LightMissionsGuiHelper", 
    "DefaultMissionsGuiHelper", 
    "absolute_import"
  ]
}

### comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

### comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper"
}

### comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper"
}

### comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

### comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper — DECLARES_METHOD → comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper — DECLARES_METHOD → comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.Comp7LightMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — DECLARES_METHOD → comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — DECLARES_METHOD → comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7_light.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:45Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
