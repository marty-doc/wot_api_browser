# gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers runtime API

- Module: gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:59Z
- Symbols: 184
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ALERTMESSAGE_CONSTANTS", 
    "AbilityParam", 
    "AbsPercentNumericTextParam", 
    "AbsPercentValueMixin", 
    "AlertData", 
    "DirectMetersTextParam", 
    "DirectNumericTextParam", 
    "DirectPercentNumericTextParam", 
    "DirectPercentValueMixin", 
    "DirectSecondsTextParam", 
    "DirectValuesMixin", 
    "DisplayValuesMixin", 
    "FRONTLINE_HIDDEN_TAG", 
    "FixedTextParam", 
    "IConnectionManager", 
    "IEpicBattleMetaGameController", 
    "MultiTextParam", 
    "MultiValuesMixin", 
    "MultipleMetersTextParam", 
    "NestedAbsPercentNumbericTextParam", 
    "NestedAbsPercentTupleValueMixin", 
    "NestedDirectPercentNumericTextParam", 
    "NestedDirectPercentValueMixin", 
    "NestedMetersTextParam", 
    "NestedNumericTextParam", 
    "NestedPercentNumericTextParam", 
    "NestedPercentValueMixin", 
    "NestedShellStunSecondsDeltaBarParam", 
    "NestedShellStunValuesMixin", 
    "NestedValuesMixin", 
    "PercentNumericTextParam", 
    "PercentValueMixin", 
    "PrimeTimeStatus", 
    "R", 
    "ReciprocalNumericTextParam", 
    "ReciprocalValuesMixin", 
    "ShellStunSecondsDeltaBarParam", 
    "ShellStunValuesMixin", 
    "SlotCategories", 
    "TextParam", 
    "_EPIC_GAME_PARAMS", 
    "_cutDigits", 
    "_getAlertStatusText", 
    "_getAttrName", 
    "_getFormattedNum", 
    "_getTimeLeftStr", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "checkIfVehicleIsHidden", 
    "createEpicParam", 
    "decimal_round", 
    "dependency", 
    "epicEquipmentParameterFormaters", 
    "first", 
    "getAlertStatusVO", 
    "getFrontLineSkills", 
    "getOfferTokenByGift", 
    "getTimeToEndStr", 
    "getTimeToStartStr", 
    "i18n", 
    "isVehLevelUnlockableInBattle", 
    "logging", 
    "makeTooltip", 
    "round_py2_style", 
    "text_styles", 
    "time_formatters", 
    "time_utils", 
    "vehicles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ALERTMESSAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALERT_MESSAGE_STATE_DEFAULT", 
    "ALERT_MESSAGE_STATE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam.updateParams

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_PERIOD_TYPES_PRIME_ALERT", 
    "_PERIOD_TYPES_WITH_BUTTON", 
    "_RES_REASON_ROOT", 
    "_RES_ROOT", 
    "_getAlertLabel", 
    "_getAlertLabelParams", 
    "_getTooltip", 
    "additionalText", 
    "alertIcon", 
    "asDict", 
    "bgVisible", 
    "buttonIcon", 
    "buttonLabel", 
    "buttonTooltip", 
    "buttonVisible", 
    "construct", 
    "constructForVehicle", 
    "isSimpleTooltip", 
    "packCallbacks", 
    "popoverAlias", 
    "shadowFilterVisible", 
    "state", 
    "statusText", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabel

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabelParams

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getTooltip

- Kind: method
- Signature: (cls, periodInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.asDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.construct

- Kind: method
- Signature: (cls, periodInfo, serverShortName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.constructForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.packCallbacks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectMetersTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectSecondsTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FRONTLINE_HIDDEN_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam.updateParams

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.changeEquippedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.enableWelcomeScreen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getActiveSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllSkillsInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getBaseEpicCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentCycleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Kind: method
- Signature: (self, cycleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getEpicSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getGroupedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelForPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelRewards

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMaxPlayerLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMergedLevelRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNextLevelXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNumAbilitySlots

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsProgressForLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveCategory

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveData

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveTechName

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonTimeRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSelectedSkills

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevelRanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStageLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStoredEpicDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getTooltipData

- Kind: method
- Signature: (self, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getValidVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasVehiclesToRent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.increaseSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurVehicleSuitable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurrentCycleActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEpicPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isMaxLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isNeedToTakeReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isReserveStack

- Kind: method
- Signature: (self, reserve)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByGift

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.selectEpicBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.storeCycle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam.updateParams

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultipleMetersTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentNumbericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedMetersTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunSecondsDeltaBarParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getEqParam", 
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getEqParam

- Kind: method
- Signature: (cls, eq, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PrimeTimeStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalNumericTextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunSecondsDeltaBarParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin._getParamValue

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.SlotCategories

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "FIREPOWER", 
    "FIRESUPPORT", 
    "MOBILITY", 
    "ORDER", 
    "RECONNAISSANCE", 
    "STEALTH", 
    "SURVIVABILITY", 
    "TACTICS", 
    "UNIVERSAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "updateParams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam", 
    "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam.updateParams

- Kind: method
- Signature: (cls, curEq, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._cutDigits

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getAlertStatusText

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getAttrName

- Kind: function
- Signature: (param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getFormattedNum

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._getTimeLeftStr

- Kind: function
- Signature: (timeStamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers._logger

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

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.checkIfVehicleIsHidden

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.createEpicParam

- Kind: function
- Signature: (curLvlEq, tooltipIdentifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getAlertStatusVO

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getFrontLineSkills

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getTimeToEndStr

- Kind: function
- Signature: (timeStamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.getTimeToStartStr

- Kind: function
- Signature: (timeStamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.isVehLevelUnlockableInBattle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ALERTMESSAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbsPercentValueMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getAlertLabelParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData._getTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.constructForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData.packCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AlertData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectMetersTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectMetersTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectPercentValueMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectSecondsTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectSecondsTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.FixedTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.IEpicBattleMetaGameController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultipleMetersTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiTextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultipleMetersTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.MultiValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentNumbericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentNumbericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedAbsPercentTupleValueMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedDirectPercentValueMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedMetersTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedMetersTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedPercentValueMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunSecondsDeltaBarParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunSecondsDeltaBarParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedShellStunValuesMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getEqParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.NestedValuesMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PercentValueMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DirectValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.PrimeTimeStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalNumericTextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ReciprocalValuesMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunSecondsDeltaBarParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunSecondsDeltaBarParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin._getParamValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.ShellStunValuesMixin — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.SlotCategories — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.AbilityParam (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.TextParam — INHERITS → gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers.DisplayValuesMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_helpers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:59Z | runtime_introspection | Read-only REPL inventory: 184 symbols and 189 relationships.
