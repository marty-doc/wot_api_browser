# battle_royale.gui.impl.lobby.views.bonus_packer runtime API

- Module: battle_royale.gui.impl.lobby.views.bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:49Z
- Symbols: 180
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BRBattlePassPointsBonusPacker", 
    "BRTokenBonusUIPacker", 
    "BR_PROGRESSION_TOKEN", 
    "BattlePassPointsBonusPacker", 
    "BonusModel", 
    "COMPLEX_TOKEN", 
    "CONDITION_GROUP_AND", 
    "CONDITION_GROUP_OR", 
    "ConditionGroupModel", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "ExtendedCurrencyBonusUIPacker", 
    "IBRProgressionOnTokensController", 
    "IEventsCache", 
    "MISSIONS_STATES", 
    "R", 
    "RewardItemModel", 
    "STP_COIN", 
    "SimpleBonusUIPacker", 
    "TokenBonusUIPacker", 
    "_buildDescription", 
    "_getSortKey", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "findFirstConditionModel", 
    "getBattlePassBonusPacker", 
    "getBonusPacker", 
    "getEventUIDataPacker", 
    "getFirstConditionModelFromQuestModel", 
    "getLocalizedBonusName", 
    "makeTooltip", 
    "mergeBonuses", 
    "packMissionItem", 
    "packQuestBonuses", 
    "splitBonuses", 
    "typing"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BRTokenBonusUIPacker__getBRProgressionTooltip", 
    "_brProgressionController", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._BRTokenBonusUIPacker__getBRProgressionTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BR_PROGRESSION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIsCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIsCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.COMPLEX_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CONDITION_GROUP_AND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CONDITION_GROUP_OR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.setItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency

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

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.Currency"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.Currency"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.Currency"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker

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

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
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

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getPrevPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgessionPointsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isFinished

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.saveCurPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.MISSIONS_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel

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

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIsCollectionEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setBigIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIsCollectionEntity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItemType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.STP_COIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker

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

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker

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

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

### battle_royale.gui.impl.lobby.views.bonus_packer._buildDescription

- Kind: function
- Signature: (conditionalModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer._getSortKey

- Kind: function
- Signature: (order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.getBattlePassBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.getBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.getEventUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.getFirstConditionModelFromQuestModel

- Kind: function
- Signature: (dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.getLocalizedBonusName

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.packMissionItem

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.packQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.bonus_packer.splitBonuses

- Kind: function
- Signature: (bonuses)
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

- battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._BRTokenBonusUIPacker__getBRProgressionTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._getToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIndex (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIsCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getLabel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getProbability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIndex (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIsCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setLabel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setProbability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.getItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.setItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel — INHERITS → gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.Currency.convertExternal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.MISSIONS_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getBigIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItemType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getOverlayType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getUserName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setBigIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItemType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setOverlayType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setUserName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:05Z | runtime_introspection | Read-only REPL inventory: 180 symbols and 163 relationships.
- 2026-12-13T12:14:49Z | runtime_introspection | Read-only REPL inventory: 180 symbols and 163 relationships.
