# fun_random.gui.impl.lobby.common.fun_view_helpers runtime API

- Module: fun_random.gui.impl.lobby.common.fun_view_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:03Z
- Symbols: 210
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.common.fun_view_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "AccountSettings", 
    "Any", 
    "BlueprintBonusTypes", 
    "BonusUIPacker", 
    "CardState", 
    "Customization3Dand2DbonusUIPacker", 
    "Dict", 
    "EventBannerState", 
    "ExtendedBlueprintBonusUIPacker", 
    "FEP_CATEGORY", 
    "FUN_RANDOM_INF_PROGR_PREV_COMPLETE_COUNT", 
    "FUN_RANDOM_INF_PROGR_PREV_COUNTER", 
    "FUN_RANDOM_MAPPING", 
    "FUN_RANDOM_PROGRESSION", 
    "FUN_RANDOM_PROGR_PREV_COUNTER", 
    "FunAccountSettings", 
    "FunRandomLootBoxTokenBonusPacker", 
    "FunRandomLootBoxVehiclesBonusUIPacker", 
    "FunRandomProgressionStage", 
    "FunRandomProgressionStatus", 
    "FunRandomQuestCardModel", 
    "FunRandomRewardLootBoxTokenBonusPacker", 
    "FunSubModesState", 
    "IItemsCache", 
    "LOOTBOX_TYPE", 
    "List", 
    "LootBoxTokensBonus", 
    "Optional", 
    "PerformanceGroup", 
    "PerformanceRiskEnum", 
    "R", 
    "RARITY_ORDER", 
    "RARITY_VALUES", 
    "Rarity", 
    "TYPE_CHECKING", 
    "TmanTemplateBonusPacker", 
    "Tuple", 
    "Union", 
    "VehiclesBonusUIPacker", 
    "_EVENT_STATE_MAP", 
    "_PERFORMANCE_GROUP_TO_RISK_ENUM", 
    "_PROGRESSION_STATUS_MAP", 
    "_getStageRarity", 
    "_packConditions", 
    "_packStage", 
    "_packTriggers", 
    "absolute_import", 
    "backport", 
    "defineProgressionStatus", 
    "dependency", 
    "findFirst", 
    "first", 
    "getCompensatedFunRandomBonusPacker", 
    "getConditionText", 
    "getDefaultBonusPackersMap", 
    "getFormattedTimeLeft", 
    "getFunRandomBonusPacker", 
    "getFunRandomEventState", 
    "getFunRandomSpecialBonusPacker", 
    "math_utils", 
    "mergeBonuses", 
    "packAdditionalRewards", 
    "packBonusModelAndTooltipData", 
    "packBonuses", 
    "packFullInfiniteProgressionConditions", 
    "packFullProgressionConditions", 
    "packInfiniteProgressionConditions", 
    "packInfiniteProgressionStage", 
    "packInfiniteProgressionState", 
    "packPerformanceAlertInfo", 
    "packProgressionActiveStage", 
    "packProgressionConditions", 
    "packProgressionStages", 
    "packProgressionState", 
    "packQuestTooltip", 
    "packStageRewards", 
    "packTrigger", 
    "sortFunProgressionBonuses", 
    "time_formatters", 
    "toRomanRangeString"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.BlueprintBonusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.CardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BlueprintBonusUIPacker"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FEP_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_INF_PROGR_PREV_COMPLETE_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_INF_PROGR_PREV_COUNTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_PROGRESSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FUN_RANDOM_PROGR_PREV_COUNTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSettings", 
    "_setSettings", 
    "getIsTriggerCompletionSeen", 
    "setIsTriggerCompletionSeen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._getSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._setSettings

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.getIsTriggerCompletionSeen

- Kind: method
- Signature: (cls, triggerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.setIsTriggerCompletionSeen

- Kind: method
- Signature: (cls, triggerID, isSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunRandomLootBoxTokenBonusPacker__isBoxAvailable", 
    "_FunRandomLootBoxTokenBonusPacker__isSuitable", 
    "_FunRandomLootBoxTokenBonusPacker__packLootBox", 
    "_getContentId", 
    "_getIconPath", 
    "_getToolTip", 
    "_pack", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable

- Kind: method
- Signature: (cls, tokenID, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox

- Kind: method
- Signature: (cls, tokenID, model, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getIconPath

- Kind: method
- Signature: (cls, iconSize, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMPENSATION_BONUSES_MAP", 
    "_getCompensation", 
    "_getVehicleCompensationTooltipContent"
  ], 
  "bases": [
    "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getCurrentPoints", 
    "getIsCompleted", 
    "getMaximumPoints", 
    "getRarity", 
    "getRequiredPoints", 
    "getRewards", 
    "getRewardsType", 
    "setCurrentPoints", 
    "setIsCompleted", 
    "setMaximumPoints", 
    "setRarity", 
    "setRequiredPoints", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getMaximumPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRequiredPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setMaximumPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRequiredPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_FINAL", 
    "ACTIVE_INFINITE_FINAL", 
    "ACTIVE_INFINITE_RESETTABLE", 
    "ACTIVE_RESETTABLE", 
    "COMPLETED_FINAL", 
    "COMPLETED_RESETTABLE", 
    "DISABLED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getAltBonusCount", 
    "getAnimateCompletion", 
    "getCurrentProgress", 
    "getDescription", 
    "getMainBonusCount", 
    "getQuestCondition", 
    "getState", 
    "getTotalPoints", 
    "getTotalProgress", 
    "getTriggerId", 
    "setAltBonusCount", 
    "setAnimateCompletion", 
    "setCurrentProgress", 
    "setDescription", 
    "setMainBonusCount", 
    "setQuestCondition", 
    "setState", 
    "setTotalPoints", 
    "setTotalProgress", 
    "setTriggerId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAltBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAnimateCompletion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getMainBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getQuestCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTriggerId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAltBonusCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAnimateCompletion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setMainBonusCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setQuestCondition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTriggerId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIconPath"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker._getIconPath

- Kind: method
- Signature: (cls, iconSize, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.FunSubModesState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LOOTBOX_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getBox

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.lootBoxID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.tokenID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "EPIC", 
    "LEGENDARY", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.fun_view_helpers._getStageRarity

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers._packConditions

- Kind: function
- Signature: (conditionModel, statusTimer, text, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers._packStage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers._packTriggers

- Kind: function
- Signature: (triggers, cardsModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.defineProgressionStatus

- Kind: function
- Signature: (progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getCompensatedFunRandomBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getConditionText

- Kind: function
- Signature: (rootStrPath, levels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFormattedTimeLeft

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFunRandomBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFunRandomEventState

- Kind: function
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.getFunRandomSpecialBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packAdditionalRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packBonuses

- Kind: function
- Signature: (bonuses, showCount, isSpecial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packFullInfiniteProgressionConditions

- Kind: function
- Signature: (modeUserName, progression, conditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packFullProgressionConditions

- Kind: function
- Signature: (modeUserName, progression, conditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packInfiniteProgressionConditions

- Kind: function
- Signature: (progression, conditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packInfiniteProgressionStage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packInfiniteProgressionState

- Kind: function
- Signature: (progression, stateModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packPerformanceAlertInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionActiveStage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionConditions

- Kind: function
- Signature: (progression, conditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionStages

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packProgressionState

- Kind: function
- Signature: (progression, stateModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packQuestTooltip

- Kind: function
- Signature: (tooltipModel, progression, assetsPointer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packStageRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.packTrigger

- Kind: function
- Signature: (cardModel, trigger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.sortFunProgressionBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.fun_view_helpers.toRomanRangeString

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

- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BlueprintBonusTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getPackers (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker.pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.CardState — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Customization3Dand2DbonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.ExtendedBlueprintBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BlueprintBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._getSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings._setSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.getIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings.setIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunAccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomLootBoxVehiclesBonusUIPacker — INHERITS → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getCurrentPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getIsCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getMaximumPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRarity (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRequiredPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.getRewardsType (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setCurrentPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setIsCompleted (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setMaximumPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRarity (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRequiredPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage.setRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStage — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomProgressionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAltBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getAnimateCompletion (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getCurrentProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getMainBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getQuestCondition (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTotalProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.getTriggerId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAltBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setAnimateCompletion (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setCurrentProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setDescription (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setMainBonusCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setQuestCondition (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setState (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalPoints (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTotalProgress (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel.setTriggerId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomQuestCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunRandomRewardLootBoxTokenBonusPacker — INHERITS → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.FunSubModesState — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.format (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.fun_view_helpers.LootBoxTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.PerformanceRiskEnum — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Rarity — INHERITS → enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.TmanTemplateBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.fun_view_helpers.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.fun_view_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.fun_view_helpers — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:22Z | runtime_introspection | Read-only REPL inventory: 210 symbols and 176 relationships.
