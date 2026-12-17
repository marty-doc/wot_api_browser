# gui.game_loading.state_machine.models runtime API

- Module: gui.game_loading.state_machine.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:16Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ContentState", 
    "ImageViewSettingsModel", 
    "LoadingMilestoneModel", 
    "Milestones", 
    "ProgressSettingsModel", 
    "StatusTextModel"
  ]
}

### gui.game_loading.state_machine.models.ContentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INVISIBLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_loading.state_machine.models.ContentState.values

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.models.ContentState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/const.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.models.ImageViewSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.models.LoadingMilestoneModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "forceApply", 
    "name", 
    "percent", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.models.Milestones

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

### gui.game_loading.state_machine.models.ProgressSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "limitPercent", 
    "minTickTimeSec", 
    "startPercent", 
    "ticksInProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.models.StatusTextModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "text"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.models.ContentState — DECLARES_METHOD → gui.game_loading.state_machine.models.ContentState.values (Runtime class dictionary)
- gui.game_loading.state_machine.models.ContentState — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.models.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.models.LoadingMilestoneModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.models.Milestones — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.models.Milestones — INHERITS → gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.models.ProgressSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.models.StatusTextModel — INHERITS → gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:16Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
