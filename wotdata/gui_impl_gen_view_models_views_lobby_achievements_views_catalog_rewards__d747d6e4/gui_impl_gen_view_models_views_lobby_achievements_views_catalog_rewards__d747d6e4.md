# gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:11:32Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DogTagType", 
    "IconBonusModel", 
    "IntEnum", 
    "RewardsModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBackgroundId", 
    "getDogTagType", 
    "getEngravingId", 
    "getId", 
    "getPurpose", 
    "setBackgroundId", 
    "setDogTagType", 
    "setEngravingId", 
    "setId", 
    "setPurpose"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getBackgroundId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getDogTagType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getEngravingId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getPurpose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setBackgroundId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setDogTagType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setEngravingId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setPurpose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.py", 
    "first_line": 39, 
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

- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getBackgroundId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getDogTagType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getEngravingId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getPurpose (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setBackgroundId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setDogTagType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setEngravingId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setPurpose (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:11:32Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
