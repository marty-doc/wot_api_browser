# armor_inspector_common.schemas runtime API

- Module: armor_inspector_common.schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:12Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### armor_inspector_common.schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ArmorInspectorConfigModel", 
    "GameParamsSchema", 
    "absolute_import", 
    "armorInspectorConfigSchema", 
    "fields"
  ]
}

### armor_inspector_common.schemas.ArmorInspectorConfigModel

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

### armor_inspector_common.schemas.ArmorInspectorConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_inspector_common.schemas.ArmorInspectorConfigModel"
}

### armor_inspector_common.schemas.ArmorInspectorConfigModel.isDisabledForVehicle

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_inspector_common.schemas.ArmorInspectorConfigModel"
}

### armor_inspector_common.schemas.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### armor_inspector_common.schemas.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "armor_inspector_common.schemas.GameParamsSchema"
}

### armor_inspector_common.schemas.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "armor_inspector_common.schemas.GameParamsSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- armor_inspector_common.schemas.ArmorInspectorConfigModel — DECLARES_METHOD → armor_inspector_common.schemas.ArmorInspectorConfigModel._reprArgs (Runtime class dictionary)
- armor_inspector_common.schemas.ArmorInspectorConfigModel — DECLARES_METHOD → armor_inspector_common.schemas.ArmorInspectorConfigModel.isDisabledForVehicle (Runtime class dictionary)
- armor_inspector_common.schemas.ArmorInspectorConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- armor_inspector_common.schemas.GameParamsSchema — DECLARES_METHOD → armor_inspector_common.schemas.GameParamsSchema.getModel (Runtime class dictionary)
- armor_inspector_common.schemas.GameParamsSchema — DECLARES_PROPERTY → armor_inspector_common.schemas.GameParamsSchema.gpKey (Runtime property descriptor)
- armor_inspector_common.schemas.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- armor_inspector_common.schemas — IMPORTS → dict2model.fields (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:31Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
