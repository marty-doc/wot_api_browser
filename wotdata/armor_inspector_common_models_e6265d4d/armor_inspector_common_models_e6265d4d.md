# armor_inspector_common.models runtime API

- Module: armor_inspector_common.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:35Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### armor_inspector_common.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ArmorInspectorConfigModel", 
    "absolute_import", 
    "models", 
    "typing"
  ]
}

### armor_inspector_common.models.ArmorInspectorConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_reprArgs", 
    "disabledVehicle", 
    "enabled", 
    "isDisabledForVehicle", 
    "linkButtonURL"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### armor_inspector_common.models.ArmorInspectorConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_inspector_common.models.ArmorInspectorConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/armor_inspector_common/models.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### armor_inspector_common.models.ArmorInspectorConfigModel.isDisabledForVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_inspector_common.models.ArmorInspectorConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/armor_inspector_common/models.py", 
    "first_line": 24, 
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

- armor_inspector_common.models.ArmorInspectorConfigModel — DECLARES_METHOD → armor_inspector_common.models.ArmorInspectorConfigModel._reprArgs (Runtime class dictionary)
- armor_inspector_common.models.ArmorInspectorConfigModel — DECLARES_METHOD → armor_inspector_common.models.ArmorInspectorConfigModel.isDisabledForVehicle (Runtime class dictionary)
- armor_inspector_common.models.ArmorInspectorConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- armor_inspector_common.models — IMPORTS → dict2model.models (Runtime module namespace reference)
- armor_inspector_common.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:35Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
