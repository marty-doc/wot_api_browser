# fun_random.gui.feature.models.custom_abilities runtime API

- Module: fun_random.gui.feature.models.custom_abilities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:22Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.models.custom_abilities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FunCustomAbility", 
    "FunCustomAbilitySlot", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromCustomEquipmentConfig", 
    "fromEquipmentItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromCustomEquipmentConfig

- Kind: method
- Signature: (cls, abilityConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "abilityConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_abilities.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromEquipmentItem

- Kind: method
- Signature: (cls, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_abilities.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ability", 
    "command", 
    "fromCustomLayoutConfig", 
    "tooltipAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.ability

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.command

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.fromCustomLayoutConfig

- Kind: method
- Signature: (cls, customAbilitiesConfig, layoutConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "customAbilitiesConfig", 
      "layoutConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_abilities.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.tooltipAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot — DECLARES_METHOD → fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.fromCustomLayoutConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.ability (Runtime property descriptor)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.command (Runtime property descriptor)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot.tooltipAlias (Runtime property descriptor)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbilitySlot — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbility — DECLARES_METHOD → fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromCustomEquipmentConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbility — DECLARES_METHOD → fun_random.gui.feature.models.custom_abilities.FunCustomAbility.fromEquipmentItem (Runtime class dictionary)
- fun_random.gui.feature.models.custom_abilities.FunCustomAbility — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_abilities — IMPORTS → items.vehicles (Runtime module namespace reference)
- fun_random.gui.feature.models.custom_abilities — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:22Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
