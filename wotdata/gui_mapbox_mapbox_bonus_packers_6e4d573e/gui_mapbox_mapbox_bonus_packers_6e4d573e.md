# gui.mapbox.mapbox_bonus_packers runtime API

- Module: gui.mapbox.mapbox_bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:26Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.mapbox.mapbox_bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BlueprintBonusTypes", 
    "BlueprintBonusUIPacker", 
    "BonusUIPacker", 
    "_MapboxBlueprintBonusUIPacker", 
    "first", 
    "getDefaultBonusPackersMap", 
    "getMapboxBonusPacker", 
    "packMapboxRewardModelAndTooltip", 
    "typing"
  ]
}

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers.BonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker"
}

### gui.mapbox.mapbox_bonus_packers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_bonus_packers.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_bonus_packers.getMapboxBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mapbox.mapbox_bonus_packers.packMapboxRewardModelAndTooltip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.mapbox.mapbox_bonus_packers.BlueprintBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker — DECLARES_METHOD → gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.mapbox.mapbox_bonus_packers._MapboxBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.mapbox.mapbox_bonus_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:26Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 14 relationships.
