# armor_inspector_common.models runtime API

- Module: armor_inspector_common.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:31Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### armor_inspector_common.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 9, 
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
  "owner_class": "armor_inspector_common.models.ArmorInspectorConfigModel"
}

### armor_inspector_common.models.ArmorInspectorConfigModel.isDisabledForVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_inspector_common.models.ArmorInspectorConfigModel"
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

- 2026-12-12T22:37:31Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
