# gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:51Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ArmorScaleModel", 
    "ColorListModel", 
    "ConfigModel", 
    "TierListModel", 
    "TierModel", 
    "absolute_import", 
    "models", 
    "typing"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ArmorScaleModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ColorListModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel.getActualColorList

- Kind: method
- Signature: (self, isColorBlind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel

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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel.getTierModel

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierModel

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

- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ArmorScaleModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ColorListModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel._reprArgs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel.getActualColorList (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.ConfigModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel.getTierModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierListModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models.TierModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models — IMPORTS → dict2model.models (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:51Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
