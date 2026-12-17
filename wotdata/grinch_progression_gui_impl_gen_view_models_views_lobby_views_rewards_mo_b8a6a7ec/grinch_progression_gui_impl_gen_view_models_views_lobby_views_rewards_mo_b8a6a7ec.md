# grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model runtime API

- Module: grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:10Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IconBonusModel", 
    "RewardRarity", 
    "RewardState", 
    "RewardsModel"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel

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

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel", 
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

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel", 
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

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel", 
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

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardRarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "EPIC", 
    "RARE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVAILABLE", 
    "CLAIMED", 
    "NOTAVAILABLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getDescription", 
    "getIconName", 
    "getId", 
    "getName", 
    "getPrice", 
    "getRarity", 
    "getState", 
    "getStep", 
    "setAmount", 
    "setDescription", 
    "setIconName", 
    "setId", 
    "setName", 
    "setPrice", 
    "setRarity", 
    "setState", 
    "setStep"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setStep

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 26, 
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

- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel.getIcon (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel.setIcon (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardRarity — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardState — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getAmount (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getIconName (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getId (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getName (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getPrice (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getRarity (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getState (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.getStep (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setAmount (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setIconName (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setId (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setName (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setPrice (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setRarity (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setState (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel.setStep (Runtime class dictionary)
- grinch_progression.gui.impl.gen.view_models.views.lobby.views.rewards_model.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:10Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 26 relationships.
