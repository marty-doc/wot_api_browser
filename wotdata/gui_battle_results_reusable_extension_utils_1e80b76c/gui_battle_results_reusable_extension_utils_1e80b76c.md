# gui.battle_results.reusable.extension_utils runtime API

- Module: gui.battle_results.reusable.extension_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:27Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.extension_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Enum", 
    "ReusableInfoFactory"
  ]
}

### gui.battle_results.reusable.extension_utils.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.extension_utils.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Kind: method
- Signature: (cls, bonusType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.addForBonusType

- Kind: method
- Signature: (cls, bonusType, key, infoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusType", 
      "key", 
      "infoCls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.avatarInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.avatarsInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.commonInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.fairplayViolationForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.personalInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.playerInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.playersInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.setDefaults

- Kind: method
- Signature: (cls, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "defaults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.squadBonusInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.teamBasesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.extension_utils.ReusableInfoFactory.vehiclesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.extension_utils.ReusableInfoFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/extension_utils.py", 
    "first_line": 71, 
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

- gui.battle_results.reusable.extension_utils.Enum — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.Enum._convert (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.extension_utils.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.extension_utils.ReusableInfoFactory — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:27Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
