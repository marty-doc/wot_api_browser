# vehicle_systems.entity_components.battle_abilities_component runtime API

- Module: vehicle_systems.entity_components.battle_abilities_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:24Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### vehicle_systems.entity_components.battle_abilities_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleAbilitiesComponent", 
    "BigWorld", 
    "VehicleComponent", 
    "absolute_import"
  ]
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getEquipmentComp", 
    "_removeHealOverTime", 
    "_removeHealing", 
    "_removeInspire", 
    "refreshBuffEffects", 
    "set_debuff", 
    "set_healOverTime", 
    "set_healing", 
    "set_healingEffect", 
    "set_inspired", 
    "set_inspiringEffect"
  ], 
  "bases": [
    "vehicle_systems.entity_components.VehicleComponent"
  ]
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._getEquipmentComp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealOverTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeInspire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.refreshBuffEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_debuff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healOverTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healingEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspired

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspiringEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/entity_components/battle_abilities_component.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.entity_components.battle_abilities_component.VehicleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._getEquipmentComp (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealOverTime (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeHealing (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent._removeInspire (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.refreshBuffEffects (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_debuff (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healOverTime (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healing (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_healingEffect (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspired (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — DECLARES_METHOD → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent.set_inspiringEffect (Runtime class dictionary)
- vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent — INHERITS → vehicle_systems.entity_components.VehicleComponent (Runtime class __bases__)
- vehicle_systems.entity_components.battle_abilities_component.VehicleComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.entity_components.battle_abilities_component — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:24Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
