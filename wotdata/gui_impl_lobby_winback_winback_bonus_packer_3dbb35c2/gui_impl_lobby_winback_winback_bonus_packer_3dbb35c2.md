# gui.impl.lobby.winback.winback_bonus_packer runtime API

- Module: gui.impl.lobby.winback.winback_bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:00Z
- Symbols: 258
- Resources: 0

## Runtime symbols

### gui.impl.lobby.winback.winback_bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "BaseBonusUIPacker", 
    "BattleMattersBlueprintBonusUIPacker", 
    "BlueprintBonusTypes", 
    "BlueprintBonusUIPacker", 
    "BlueprintTypes", 
    "BonusUIPacker", 
    "DiscountVehicleBonusModel", 
    "GOODIE_VARIETY", 
    "GoodiesBonus", 
    "IGoodiesCache", 
    "IItemsCache", 
    "IWinbackController", 
    "NationalBlueprintOfferBonus", 
    "OrderedDict", 
    "R", 
    "RentType", 
    "RentVehicleBonusModel", 
    "RewardName", 
    "TokensBonus", 
    "VehicleBonusModel", 
    "VehicleSelectableBonusModel", 
    "VehiclesBonus", 
    "WINBACK_DISCOUNTS", 
    "WinbackBlueprintBonusModel", 
    "WinbackBlueprintUIPacker", 
    "WinbackDiscountBonusUIPacker", 
    "WinbackSelectableBonus", 
    "WinbackVehicleBonus", 
    "WinbackVehicleDiscountBonus", 
    "WinbackVehiclesBonusUIPacker", 
    "_BONUS_COUNT", 
    "_RENT_MAP", 
    "_getCount", 
    "_logger", 
    "cutVehDiscountsFromBonuses", 
    "cutVehicles", 
    "cutWinbackBonuses", 
    "cutWinbackTokens", 
    "deepcopy", 
    "defaultdict", 
    "dependency", 
    "getDefaultBonusPackersMap", 
    "getDiscountFromBlueprint", 
    "getDiscountFromGoody", 
    "getFragmentType", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getWinbackBonusPacker", 
    "getWinbackBonuses", 
    "getWinbackMapping", 
    "handleVehicleBonuses", 
    "handleWinbackBonusesData", 
    "handleWinbackDiscounts", 
    "handleWinbackOfferTokens", 
    "logging", 
    "packWinbackBonusModelAndTooltipData", 
    "typing"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "collectionItemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getNationalLbl", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "BLUEPRINTS", 
    "BLUEPRINTS_ANY", 
    "FINAL_BLUEPRINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusModel", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsSelected", 
    "getNewExp", 
    "getNewPrice", 
    "getOldExp", 
    "getOldPrice", 
    "setIsSelected", 
    "setNewExp", 
    "setNewPrice", 
    "setOldExp", 
    "setOldPrice"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewExp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldExp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/discount_vehicle_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GOODIE_VARIETY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__itemTooltip

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Kind: method
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getGoodies

- Kind: method
- Signature: (self, goodieGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getBoosters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDemountKits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1835, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getMentoringLicenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getRecertificationForms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IItemsCache"
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.IWinbackController"
}

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "displayedBonusData", 
    "getGiftCount", 
    "getInventoryCount", 
    "getOfferIcon", 
    "getOfferName"
  ], 
  "bases": [
    "account_helpers.offers.offer_bonuses.OfferBonusMixin", 
    "gui.server_events.bonuses.NationalBlueprintBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.displayedBonusData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus"
}

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getGiftCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/offer_bonuses.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLES", 
    "TIME", 
    "WINS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getRentDuration", 
    "getRentType", 
    "setRentDuration", 
    "setRentType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/rent_vehicle_bonus_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/rent_vehicle_bonus_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/rent_vehicle_bonus_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentDuration

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/rent_vehicle_bonus_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/rent_vehicle_bonus_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.RewardName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "SELECTABLE_VEHICLE_DISCOUNT", 
    "SELECTABLE_VEHICLE_FOR_GIFT", 
    "VEHICLE_DISCOUNT", 
    "VEHICLE_FOR_GIFT", 
    "VEHICLE_FOR_RENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.TokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getExpDiscount", 
    "getIsElite", 
    "getIsFromStorage", 
    "getNation", 
    "getPriceDiscount", 
    "getUserName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setExpDiscount", 
    "setIsElite", 
    "setIsFromStorage", 
    "setNation", 
    "setPriceDiscount", 
    "setUserName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getExpDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsFromStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getPriceDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setExpDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsFromStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setPriceDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_bonus_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getExpDiscount", 
    "getPriceDiscount", 
    "getVehicleLvl", 
    "setExpDiscount", 
    "setPriceDiscount", 
    "setVehicleLvl"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getExpDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getPriceDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setExpDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setPriceDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/vehicle_selectable_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehInfo", 
      "iconSize", 
      "align", 
      "withCounts"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small", 
      "right", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleInfo", 
      "iconGetter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 2142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WINBACK_DISCOUNTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getAmountInStorage", 
    "getIsSelected", 
    "setAmountInStorage", 
    "setIsSelected"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.blueprint_bonus_model.BlueprintBonusModel"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_blueprint_bonus_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getAmountInStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_blueprint_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getIsSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_blueprint_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setAmountInStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_blueprint_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setIsSelected

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/winback/winback_blueprint_bonus_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getVehicleModel", 
    "_packVehicleModel"
  ], 
  "bases": [
    "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._getVehicleModel

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._packVehicleModel

- Kind: method
- Signature: (vehicle, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "bonus", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getFirstGift", 
    "getLevel", 
    "getPurchaseDiscount", 
    "getResearchDiscount", 
    "getToken", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getFirstGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getPurchaseDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getResearchDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_createVehicleTooltip", 
    "_getRentTooltip", 
    "_getVehData", 
    "getCrewLevel", 
    "getRentData", 
    "getRentName", 
    "getRentType", 
    "getRentValue", 
    "getTooltip", 
    "getUnlockModules", 
    "getVehicle", 
    "getVehicleCDs", 
    "isRent"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._createVehicleTooltip

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getRentTooltip

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getVehData

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getCrewLevel

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentData

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentName

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentType

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentValue

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getUnlockModules

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicle

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicleCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.isRent

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createVehicleTooltip", 
    "_getBlueprintCount", 
    "_getPrices", 
    "currencyDiscount", 
    "getPrices", 
    "getResources", 
    "getXPs", 
    "goodiesCache", 
    "xpDiscount"
  ], 
  "bases": [
    "gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._createVehicleTooltip

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getBlueprintCount

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getPrices

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getPrices

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getResources

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getXPs

- Kind: method
- Signature: (self, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonuses.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createVehicleModel", 
    "_getPackMethod", 
    "_getVehicleModel", 
    "_itemsCache", 
    "_pack", 
    "_packDiscountData", 
    "_packRentData", 
    "_packVehicleModel", 
    "getToolTip", 
    "packSelectableVehicleReward", 
    "packVehicleRewards"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._createVehicleModel

- Kind: method
- Signature: (cls, vehCD, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehCD", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getPackMethod

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getVehicleModel

- Kind: method
- Signature: (cls, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isRent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packDiscountData

- Kind: method
- Signature: (vehicle, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "bonus", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packRentData

- Kind: method
- Signature: (vehicle, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "bonus", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packVehicleModel

- Kind: method
- Signature: (vehicle, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "bonus", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packSelectableVehicleReward

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packVehicleRewards

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer._BONUS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.winback.winback_bonus_packer._getCount

- Kind: function
- Signature: (bonusData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.winback.winback_bonus_packer.cutVehDiscountsFromBonuses

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.cutVehicles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusesData", 
      "winbackData"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.cutWinbackBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusesData", 
      "winbackData", 
      "received"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.cutWinbackTokens

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusesData", 
      "winbackData"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.winback.winback_bonus_packer.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getDiscountFromBlueprint

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getDiscountFromGoody

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ifragmentCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/blueprints/FragmentTypes.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getWinbackBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getWinbackBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonuses", 
      "received"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.getWinbackMapping

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.handleVehicleBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.handleWinbackBonusesData

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.handleWinbackDiscounts

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.handleWinbackOfferTokens

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.winback.winback_bonus_packer.packWinbackBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "packer", 
      "model", 
      "tooltipData", 
      "sort"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/winback/winback_bonus_packer.py", 
    "first_line": 368, 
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

- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BattleMattersBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getNewPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.getOldPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setNewPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldExp (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel.setOldPrice (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.DiscountVehicleBonusModel — INHERITS → gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.GoodiesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getGiftCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getInventoryCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.getOfferName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus.displayedBonusData (Runtime property descriptor)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — INHERITS → account_helpers.offers.offer_bonuses.OfferBonusMixin (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.NationalBlueprintOfferBonus — INHERITS → gui.server_events.bonuses.NationalBlueprintBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.RentType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentDuration (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.getRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentDuration (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel.setRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.RentVehicleBonusModel — INHERITS → gui.impl.gen.view_models.views.lobby.winback.vehicle_bonus_model.VehicleBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.RewardName — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getNation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setNation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setExpDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setPriceDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehicleSelectableBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getAmountInStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setAmountInStorage (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.blueprint_bonus_model.BlueprintBonusModel (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackBlueprintUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._getVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker._packVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackDiscountBonusUIPacker — INHERITS → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getFirstGift (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getPurchaseDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getResearchDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackSelectableBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getRentTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus._getVehData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getCrewLevel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getRentValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getUnlockModules (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicle (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.getVehicleCDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus.isRent (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._createVehicleTooltip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getBlueprintCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus._getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getPrices (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getResources (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus.getXPs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehicleDiscountBonus — INHERITS → gui.impl.lobby.winback.winback_bonuses.WinbackVehicleBonus (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._createVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getPackMethod (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._getVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packDiscountData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packRentData (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker._packVehicleModel (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packSelectableVehicleReward (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker.packVehicleRewards (Runtime class dictionary)
- gui.impl.lobby.winback.winback_bonus_packer.WinbackVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_bonus_packer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_bonus_packer — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonus_packer — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:00Z | runtime_introspection | Read-only REPL inventory: 258 symbols and 239 relationships.
