# comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:33Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "COMPLEX_TOKEN", 
    "Comp7LightDailyQuestUIDataPacker", 
    "Comp7LightTokenBonusUIPacker", 
    "Currency", 
    "DailyQuestUIDataPacker", 
    "EVENT_TYPE", 
    "IComp7LightProgressionController", 
    "R", 
    "RewardItemModel", 
    "SimpleBonusUIPacker", 
    "TokenBonusUIPacker", 
    "_CurrencyBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "getBattlePassBonusPacker", 
    "getComp7LightBonusPacker", 
    "getComp7LightEventUIDataPacker", 
    "getLocalizedBonusName", 
    "makeTooltip", 
    "packQuestBonusModelAndTooltipData", 
    "typing"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.COMPLEX_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonuses"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.DailyQuestUIDataPacker"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_COMP7_LIGHT_PROGRESSION_TOKEN", 
    "_Comp7LightTokenBonusUIPacker__getComp7LightProgressionTooltip", 
    "_comp7LightProgressionController", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._Comp7LightTokenBonusUIPacker__getComp7LightProgressionTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker._resolveQuestIcon

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurrentStageData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionLevelsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.progressionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "SIZE_ADAPTIVE", 
    "SIZE_BIG", 
    "SIZE_SMALL", 
    "_initialize", 
    "getBigIcon", 
    "getIcon", 
    "getId", 
    "getIsCollectionEntity", 
    "getItem", 
    "getItemType", 
    "getOverlayType", 
    "getType", 
    "getUserName", 
    "setBigIcon", 
    "setIcon", 
    "setId", 
    "setIsCollectionEntity", 
    "setItem", 
    "setItemType", 
    "setOverlayType", 
    "setType", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIsCollectionEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIsCollectionEntity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getBattlePassBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getComp7LightBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getComp7LightEventUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getLocalizedBonusName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.packQuestBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.DailyQuestUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._Comp7LightTokenBonusUIPacker__getComp7LightProgressionTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.convertExternal (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyExternalName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyInternalName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getBigIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItemType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getOverlayType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setBigIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItemType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setOverlayType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:43Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 79 relationships.
- 2026-12-13T12:16:33Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 79 relationships.
