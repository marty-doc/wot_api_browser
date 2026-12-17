# story_mode.gui.battle_results.templates runtime API

- Module: story_mode.gui.battle_results.templates
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:00Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### story_mode.gui.battle_results.templates

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ArenaDateTimeItem", 
    "ArenaDurationItem", 
    "FinishReasonItem", 
    "FinishResultItem", 
    "IsForceOnboardingItem", 
    "MissionIdItem", 
    "ProgressionInfoItem", 
    "RewardsBlock", 
    "STORY_MODE_RESULTS_BLOCK", 
    "VehicleBlock", 
    "VehicleNameItem", 
    "_RECORD", 
    "_STORY_MODE_VO_META", 
    "_VEHICLE_VO_META", 
    "absolute_import", 
    "base"
  ]
}

### story_mode.gui.battle_results.templates.ArenaDateTimeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.ArenaDateTimeItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.ArenaDateTimeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.ArenaDurationItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.ArenaDurationItem._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.ArenaDurationItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/common.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.FinishReasonItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.FinishReasonItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.FinishReasonItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.FinishResultItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.FinishResultItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.FinishResultItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.IsForceOnboardingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.IsForceOnboardingItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.IsForceOnboardingItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.MissionIdItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.MissionIdItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.MissionIdItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.ProgressionInfoItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.ProgressionInfoItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.ProgressionInfoItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.RewardsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_battlePass", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### story_mode.gui.battle_results.templates.RewardsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.RewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.VehicleBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### story_mode.gui.battle_results.templates.VehicleBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.VehicleBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates.VehicleNameItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_convert", 
    "_storyModeCtrl"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### story_mode.gui.battle_results.templates.VehicleNameItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode.gui.battle_results.templates.VehicleNameItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "story_mode/scripts/client/story_mode/gui/battle_results/components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode.gui.battle_results.templates._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- story_mode.gui.battle_results.templates.ArenaDateTimeItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.ArenaDateTimeItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.ArenaDateTimeItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.ArenaDurationItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.ArenaDurationItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.ArenaDurationItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.FinishReasonItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.FinishReasonItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.FinishReasonItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.FinishResultItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.FinishResultItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.FinishResultItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.IsForceOnboardingItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.IsForceOnboardingItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.IsForceOnboardingItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.MissionIdItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.MissionIdItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.MissionIdItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.ProgressionInfoItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.ProgressionInfoItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.ProgressionInfoItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates.RewardsBlock — DECLARES_METHOD → story_mode.gui.battle_results.templates.RewardsBlock.setRecord (Runtime class dictionary)
- story_mode.gui.battle_results.templates.RewardsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- story_mode.gui.battle_results.templates.VehicleBlock — DECLARES_METHOD → story_mode.gui.battle_results.templates.VehicleBlock.setRecord (Runtime class dictionary)
- story_mode.gui.battle_results.templates.VehicleBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- story_mode.gui.battle_results.templates.VehicleNameItem — DECLARES_METHOD → story_mode.gui.battle_results.templates.VehicleNameItem._convert (Runtime class dictionary)
- story_mode.gui.battle_results.templates.VehicleNameItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- story_mode.gui.battle_results.templates._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode.gui.battle_results.templates — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:00Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
