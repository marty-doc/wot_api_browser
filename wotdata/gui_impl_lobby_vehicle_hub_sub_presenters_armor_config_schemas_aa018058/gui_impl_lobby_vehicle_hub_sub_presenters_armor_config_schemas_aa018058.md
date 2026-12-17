# gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:51Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ArmorScaleModel", 
    "ColorListModel", 
    "ConfigModel", 
    "TIER_MAX_VALUE", 
    "TIER_MIN_VALUE", 
    "TierListModel", 
    "TierModel", 
    "absolute_import", 
    "armorScaleSchema", 
    "colorListSchema", 
    "configSchema", 
    "fields", 
    "schemas", 
    "tierListSchema", 
    "tierSchema", 
    "validate"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ArmorScaleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "max", 
    "min"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ColorListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "noDamage", 
    "normalArmor", 
    "ricochet", 
    "spacedArmor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_reprArgs", 
    "blendingAlpha", 
    "blindColorList", 
    "colorList", 
    "getActualColorList", 
    "tierList"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/models.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel.getActualColorList

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isColorBlind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/models.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TIER_MAX_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TIER_MIN_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getTierModel", 
    "tier"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel.getTierModel

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tier"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/models.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "defaultVehicle", 
    "normalArmor", 
    "number", 
    "spacedArmor"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ArmorScaleModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ColorListModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel.getActualColorList (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel.getTierModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierListModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas.TierModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas — IMPORTS → dict2model.fields (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas — IMPORTS → dict2model.schemas (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas — IMPORTS → dict2model.validate (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:51Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
