# frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model runtime API

- Module: frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:16Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ClaimState", 
    "Enum", 
    "FrontlineRewardModel", 
    "IconBonusModel"
  ]
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.ClaimState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLAIMABLE", 
    "STATIC", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.Enum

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

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.Enum", 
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

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getClaimState", 
    "getId", 
    "getOverlayType", 
    "getType", 
    "setClaimState", 
    "setId", 
    "setOverlayType", 
    "setType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getClaimState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setClaimState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/frontline_reward_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel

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

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel", 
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

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel", 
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

### frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.ClaimState — INHERITS → enum.Enum (Runtime class __bases__)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.Enum — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.Enum._convert (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel._initialize (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getClaimState (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getId (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getOverlayType (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.getType (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setClaimState (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setId (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setOverlayType (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel.setType (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.FrontlineRewardModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel._initialize (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel.getIcon (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel — DECLARES_METHOD → frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel.setIcon (Runtime class dictionary)
- frontline.gui.impl.gen.view_models.views.lobby.views.frontline_reward_model.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:16Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
