# gui.impl.lobby.battle_matters.battle_matters_bonus_packer runtime API

- Module: gui.impl.lobby.battle_matters.battle_matters_bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:21Z
- Symbols: 202
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACHIEVEMENT_BLOCK", 
    "BaseBonusUIPacker", 
    "BattleMattersBlueprintBonusUIPacker", 
    "BattleMattersDossierBonusUIPacker", 
    "BattleMattersEntitlementsBonusUIPacker", 
    "BattleMattersMainViewModel", 
    "BattleMattersTokenBonusUIPacker", 
    "BattleMattersVehicleModel", 
    "BattleMattersVehiclesBonusUIPacker", 
    "BlueprintBonusTypes", 
    "BlueprintBonusUIPacker", 
    "BlueprintsBonusSubtypes", 
    "BonusUIPacker", 
    "Currency", 
    "DossierBonusUIPacker", 
    "ExtendedItemBonusUIPacker", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IBattleMattersController", 
    "IconBonusModel", 
    "NONE_INDEX", 
    "PREMIUM_ENTITLEMENTS", 
    "R", 
    "SELECTABLE_BONUS_NAME", 
    "SLOT_HIGHLIGHT_TYPES", 
    "SelectableBonusPacker", 
    "TOOLTIPS_CONSTANTS", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "_CUSTOMIZATIONS_ORDER", 
    "_CUSTOM_SORT_KEY", 
    "_DEVICES_TYPES_ORDER", 
    "_ITEMS_TYPES_ORDER", 
    "_REWARDS_ORDER", 
    "_blueprintsNationSortKey", 
    "_customizationsSortKey", 
    "_itemsSortKey", 
    "_logger", 
    "_vehiclesSortKey", 
    "absolute_import", 
    "backport", 
    "battleMattersSortKey", 
    "blueprintsSortKey", 
    "bonusesSortKey", 
    "dependency", 
    "first", 
    "getBattleMattersBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getIconResourceName", 
    "getNationLessName", 
    "indexesSortKey", 
    "logging", 
    "typing"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ACHIEVEMENT_BLOCK

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "CLIENT", 
    "EPIC_BATTLE", 
    "FALLOUT", 
    "FORT", 
    "HISTORICAL", 
    "RARE", 
    "RATED_7X7", 
    "SINGLE", 
    "SINGLE_7X7", 
    "STEAM", 
    "TEAM_7X7", 
    "TOTAL", 
    "UNIQUE"
  ], 
  "bases": []
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ITEMS_TO_SKIP", 
    "_packAchievements"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ITEMS_TO_SKIP", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ARG_QUEST_ID", 
    "NAME_TOKEN_REWARD", 
    "NAME_VEHICLE_REWARD", 
    "_initialize", 
    "getIsRewardsViewOpen", 
    "getQuestProgressType", 
    "getQuests", 
    "getQuestsType", 
    "onClose", 
    "onSelectDelayedReward", 
    "onShowAnimForQuest", 
    "onShowMainReward", 
    "onShowManual", 
    "onShowManualForQuest", 
    "onShowView", 
    "questProgress", 
    "setIsRewardsViewOpen", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getIsRewardsViewOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestProgressType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.questProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel"
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setIsRewardsViewOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_main_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleMattersTokenBonusUIPacker__battleMattersController", 
    "_BattleMattersTokenBonusUIPacker__isVehicleReceived", 
    "_getToolTip", 
    "_getTooltipSpecialAlias", 
    "_makeRewardItemModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.selectable_reward.bonus_packers.SelectableBonusPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._BattleMattersTokenBonusUIPacker__isVehicleReceived

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._makeRewardItemModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsElite", 
    "getIsInHangar", 
    "getLevel", 
    "getNation", 
    "getRentLength", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getUserName", 
    "getVehCD", 
    "getVehName", 
    "getVehType", 
    "setIndex", 
    "setIsElite", 
    "setIsInHangar", 
    "setLevel", 
    "setNation", 
    "setRentLength", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setUserName", 
    "setVehCD", 
    "setVehName", 
    "setVehType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsInHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getRentLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsInHangar

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setRentLength

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_matters/battle_matters_vehicle_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusTypes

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintsBonusSubtypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "FINAL_FRAGMENT", 
    "NATION_FRAGMENT", 
    "RANDOM_FRAGMENT", 
    "RANDOM_NATIONAL_FRAGMENT", 
    "UNIVERSAL_FRAGMENT", 
    "USE_CONGRATS", 
    "VEHICLE_FRAGMENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getAchievementTooltip", 
    "_getBadgeTooltip", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packAchievements", 
    "_packBadges", 
    "_packSingleAchievement", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 946, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 937, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 888, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "achievement", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 892, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "cls", 
      "bonus", 
      "dossierIconName", 
      "dossierNamePostfix", 
      "dossierValue", 
      "dossierLabel", 
      "recordName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController"
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SLOT_HIGHLIGHT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SelectableBonusPacker__getBonusOffer", 
    "_SelectableBonusPacker__offersProvider", 
    "_getContentId", 
    "_getToolTip", 
    "_getTooltipSpecialAlias", 
    "_makeRewardItemModel", 
    "_pack", 
    "_packSingleBonus", 
    "getValue"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._makeRewardItemModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker.getValue

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus", 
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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "isRent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rentDays"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._blueprintsNationSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._customizationsSortKey

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._itemsSortKey

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._logger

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer._vehiclesSortKey

- Kind: function
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.battleMattersSortKey

- Kind: function
- Signature: (rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.blueprintsSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.bonusesSortKey

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getBattleMattersBonusPacker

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
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getDefaultBonusPackersMap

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getIconResourceName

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
    "first_line": 3008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.getNationLessName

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

### gui.impl.lobby.battle_matters.battle_matters_bonus_packer.indexesSortKey

- Kind: function
- Signature: (sequence, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_matters/battle_matters_bonus_packer.py", 
    "first_line": 102, 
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

- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._getNationalLbl (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersDossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersEntitlementsBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getIsRewardsViewOpen (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestProgressType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.getQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setIsRewardsViewOpen (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.setQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel.questProgress (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersMainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._BattleMattersTokenBonusUIPacker__isVehicleReceived (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._makeRewardItemModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersTokenBonusUIPacker — INHERITS → gui.selectable_reward.bonus_packers.SelectableBonusPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIndex (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getIsInHangar (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getNation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getRentLength (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getTooltipId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.getVehType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIndex (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsElite (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setIsInHangar (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setNation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setRentLength (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setTooltipId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehCD (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel.setVehType (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehicleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BattleMattersVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BlueprintsBonusSubtypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.ExtendedItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.fini (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.init (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — DECLARES_PROPERTY → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SLOT_HIGHLIGHT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._getTooltipSpecialAlias (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._makeRewardItemModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.SelectableBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.compensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.format (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — DECLARES_METHOD → gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.battle_matters.battle_matters_bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:21Z | runtime_introspection | Read-only REPL inventory: 202 symbols and 188 relationships.
