# comp7.gui.impl.lobby.missions.missions_helpers runtime API

- Module: comp7.gui.impl.lobby.missions.missions_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:57:34Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.missions.missions_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Comp7MissionsGuiHelper", 
    "DefaultMissionsGuiHelper", 
    "absolute_import"
  ]
}

### comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

### comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/missions/missions_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper — DECLARES_METHOD → comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper — DECLARES_METHOD → comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — DECLARES_METHOD → comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — DECLARES_METHOD → comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:57:34Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
