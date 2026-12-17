# gui.impl.gen.view_models.views.lobby.awards.reward_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.awards.reward_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:11:36Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.awards.reward_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IntEnum", 
    "ItemBonusModel", 
    "RentTypeEnum", 
    "RewardModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum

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

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getItem", 
    "getOverlayType", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/item_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/item_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/item_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/item_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/item_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES", 
    "DAYS", 
    "NONE", 
    "WINS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIconBig", 
    "getIconSmall", 
    "getIsFromStorage", 
    "getIsVehicleOnChoice", 
    "getItem", 
    "getItemID", 
    "getUserName", 
    "getVehicleLevel", 
    "getVehicleRentType", 
    "getVehicleRentValue", 
    "getVehicleType", 
    "setIcon", 
    "setIconBig", 
    "setIconSmall", 
    "setIsFromStorage", 
    "setIsVehicleOnChoice", 
    "setItem", 
    "setItemID", 
    "setUserName", 
    "setVehicleLevel", 
    "setVehicleRentType", 
    "setVehicleRentValue", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsFromStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsVehicleOnChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsFromStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsVehicleOnChoice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItemID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 73, 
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

- gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getOverlayType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setOverlayType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconBig (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconSmall (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsFromStorage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItemID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconBig (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconSmall (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsFromStorage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItemID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:11:36Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 35 relationships.
