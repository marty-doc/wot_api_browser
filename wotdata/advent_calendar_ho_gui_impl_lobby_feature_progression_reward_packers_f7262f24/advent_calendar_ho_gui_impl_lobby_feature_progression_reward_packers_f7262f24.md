# advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:13Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseLootboxTokensPacker", 
    "LOOTBOX_TOKEN_PREFIX", 
    "LootboxTokensPacker", 
    "ProgressionBonusUIPacker", 
    "R", 
    "TooltipData", 
    "absolute_import", 
    "getProgressionBonusMapping", 
    "getProgressionBonusPacker", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_adventController", 
    "_getContentId", 
    "_pack", 
    "getCustomToolTip", 
    "packTooltipPayload"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.getCustomToolTip

- Kind: method
- Signature: (cls, bonus, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.packTooltipPayload

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContentId", 
    "getCustomToolTip"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.getCustomToolTip

- Kind: method
- Signature: (cls, bonus, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getCustomToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BonusUIPacker"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker.getCustomToolTip

- Kind: method
- Signature: (self, bonus, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData"
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.getProgressionBonusMapping

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.getProgressionBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/progression_reward_packers.py", 
    "first_line": 17, 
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

- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker._pack (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker.packTooltipPayload (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.BaseLootboxTokensPacker — INHERITS → advent_calendar.gui.impl.lobby.feature.progression_reward_packers.BaseProgressionRewardPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker._getContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker — INHERITS → advent_calendar.gui.impl.lobby.feature.progression_reward_packers.LootboxTokensPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker.getCustomToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.ProgressionBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._asdict (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._make (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData._replace (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isSpecial (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialAlias (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.specialArgs (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData.tooltip (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.progression_reward_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:13Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 20 relationships.
