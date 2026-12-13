# last_stand.gui.impl.lobby.widgets.difficulty_view runtime API

- Module: last_stand.gui.impl.lobby.widgets.difficulty_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:22Z
- Symbols: 287
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.widgets.difficulty_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsKeys", 
    "DEFAULT_DIFFICULTY_MODIFIER", 
    "DifficultyItemModel", 
    "DifficultyLevel", 
    "DifficultyTooltipView", 
    "DifficultyView", 
    "DifficultyViewModel", 
    "IDifficultyLevelController", 
    "IGlobalListener", 
    "ILSController", 
    "ILSDifficultyMissionsController", 
    "IPlatoonController", 
    "IUnitListener", 
    "LastStandSquadEntity", 
    "R", 
    "StateEnum", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getFormattedMissionsList", 
    "prbEntityProperty"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings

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

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettingsKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AMMO_PANEL_PRESET", 
    "AWARD_UNLOCK_LEVELS", 
    "CAROUSEL_FILTER_DEF", 
    "CHAT_FIRST_SEEN", 
    "EVENT_KEY", 
    "FAVORITES_VEHICLE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_EVENT_NEW", 
    "IS_VOIP_IN_BATTLE_ACTIVATED", 
    "META_INTRO_VIEW_SHOWED", 
    "PERSISTENT_EVENT_KEY", 
    "PROMO_SCREEN_SHOWED", 
    "SELECTED_LEVEL", 
    "SOUND", 
    "STORY_POINT_VOICEOVER_MUTED", 
    "UNLOCK_LEVELS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DEFAULT_DIFFICULTY_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissions", 
    "getIsLocked", 
    "getIsNew", 
    "getLevel", 
    "getMissionCount", 
    "getModifier", 
    "getState", 
    "setCompletedMissions", 
    "setIsLocked", 
    "setIsNew", 
    "setLevel", 
    "setMissionCount", 
    "setModifier", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getCompletedMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getMissionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getModifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setCompletedMissions

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsNew

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setMissionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setModifier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "EASY", 
    "HARD", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_DifficultyTooltipView__completedMissions", 
    "_DifficultyTooltipView__difficulty", 
    "_DifficultyTooltipView__isHangar", 
    "_DifficultyTooltipView__isLocked", 
    "_DifficultyTooltipView__state", 
    "_MAX_BONUSES_IN_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_DifficultyView__fillViewModel", 
    "_DifficultyView__onSwitchLevel", 
    "_DifficultyView__onUpdateDifficultyLevelsViewState", 
    "_DifficultyView__select", 
    "_DifficultyView__selectLevel", 
    "_DifficultyView__updateLevelStatus", 
    "_DifficultyView__updateMissionsStatus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_difficultyCtrl", 
    "_onLoading", 
    "_platoonCtrl", 
    "_subscribe", 
    "_unsubscribe", 
    "createToolTipContent", 
    "lsCtrl", 
    "lsMissionsCtrl", 
    "onPrbEntitySwitched", 
    "onUnitFlagsChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "prbEntity", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onSwitchLevel

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__select

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateLevelStatus

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateMissionsStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDifficulties", 
    "getDifficultiesType", 
    "getIsDisabled", 
    "getIsSearchingPlatoon", 
    "onSwitchLevel", 
    "setDifficulties", 
    "setIsDisabled", 
    "setIsSearchingPlatoon"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficulties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficultiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsSearchingPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setDifficulties

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsSearchingPlatoon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addArenaIDToCache", 
    "getAggregatedMissionRewards", 
    "getCompletedMissionsIndexByDifficulty", 
    "getIndexes", 
    "getMission", 
    "getMissionByIndex", 
    "getMissionIDByIndex", 
    "getMissionsCount", 
    "isArenaIDInCache", 
    "isEnabled", 
    "isProgressCompleted", 
    "missionsSorted", 
    "onDifficultyMissionsStatusUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.addArenaIDToCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getAggregatedMissionRewards

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getIndexes

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMission

- Kind: method
- Signature: (self, missionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionIDByIndex

- Kind: method
- Signature: (self, difficulty, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionsCount

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isArenaIDInCache

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.missionsSorted

- Kind: method
- Signature: (self, difficulty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "onUnitCurfewChanged", 
    "onUnitErrorReceived", 
    "onUnitExtraChanged", 
    "onUnitFlagsChanged", 
    "onUnitMembersListChanged", 
    "onUnitPlayerAdded", 
    "onUnitPlayerBecomeCreator", 
    "onUnitPlayerEnterOrLeaveArena", 
    "onUnitPlayerInfoChanged", 
    "onUnitPlayerNoLongerCreator", 
    "onUnitPlayerOnlineStatusChanged", 
    "onUnitPlayerProfileVehicleChanged", 
    "onUnitPlayerRemoved", 
    "onUnitPlayerRolesChanged", 
    "onUnitPlayerStateChanged", 
    "onUnitPlayerVehDictChanged", 
    "onUnitPlayersListChanged", 
    "onUnitRejoin", 
    "onUnitRosterChanged", 
    "onUnitSearchFlagsChanged", 
    "onUnitSettingChanged", 
    "onUnitSizeChanged", 
    "onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.listener.IUnitIntroListener"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitCurfewChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitErrorReceived

- Kind: method
- Signature: (self, errorCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitExtraChanged

- Kind: method
- Signature: (self, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitFlagsChanged

- Kind: method
- Signature: (self, flags, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitMembersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerAdded

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerBecomeCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerEnterOrLeaveArena

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerInfoChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerNoLongerCreator

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerOnlineStatusChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerProfileVehicleChanged

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRemoved

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRolesChanged

- Kind: method
- Signature: (self, pInfo, pPermissions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerStateChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerVehDictChanged

- Kind: method
- Signature: (self, pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayersListChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRejoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRosterChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSearchFlagsChanged

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSettingChanged

- Kind: method
- Signature: (self, opCode, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSizeChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_LastStandSquadEntity__createUnitLeaveMeta", 
    "_LastStandSquadEntity__difficultyLevelCtrl", 
    "_LastStandSquadEntity__getLeaveSquadBuilder", 
    "_LastStandSquadEntity__showBuilderDialog", 
    "_LastStandSquadEntity__showEventDisabledDialog", 
    "_LastStandSquadEntity__updateQueueTypeFromUnit", 
    "_LastStandSquadEntity__updateVehiclesWatcher", 
    "_createActionsHandler", 
    "_createActionsValidator", 
    "_createScheduler", 
    "_goToHangar", 
    "_onInventoryVehiclesUpdated", 
    "_onLevelsInfoReady", 
    "_onServerSettingChanged", 
    "_onUnitMemberVehiclesChanged", 
    "_setDifficultyLevel", 
    "_showUnitActionNames", 
    "_updateEntityType", 
    "currentQueueType", 
    "doAction", 
    "doBattleQueue", 
    "eventsCache", 
    "fini", 
    "getConfirmDialogMeta", 
    "getQueueType", 
    "init", 
    "leave", 
    "loadHangar", 
    "lobbyContext", 
    "lsCtrl", 
    "lsVehicleCtrl", 
    "prbEntity", 
    "setReserve", 
    "showDialog", 
    "storage", 
    "unit_onUnitExtraChanged", 
    "unit_onUnitPlayerRemoved", 
    "unit_onUnitPlayerRoleChanged", 
    "unit_onUnitVehicleChanged", 
    "unit_onUnitVehiclesChanged"
  ], 
  "bases": [
    "gui.prb_control.entities.base.squad.entity.SquadEntity"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createScheduler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._goToHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onInventoryVehiclesUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onLevelsInfoReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onServerSettingChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onUnitMemberVehiclesChanged

- Kind: method
- Signature: (self, accoundDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._setDifficultyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._showUnitActionNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._updateEntityType

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.currentQueueType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doBattleQueue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.fini

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getConfirmDialogMeta

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.leave

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.loadHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.setReserve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.showDialog

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitExtraChanged

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRemoved

- Kind: method
- Signature: (self, playerID, playerData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged

- Kind: method
- Signature: (self, playerID, prevRoleFlags, nextRoleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehicleChanged

- Kind: method
- Signature: (self, dbID, vehInvID, vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehiclesChanged

- Kind: method
- Signature: (self, dbID, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DEFAULT", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent"
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.getFormattedMissionsList

- Kind: function
- Signature: (missionsIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand.gui.impl.lobby.widgets.difficulty_view.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettingsKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._getValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._readUserSection (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings._setValue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.convert (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isCleanPC (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.rebindKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setCounters (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFavorites (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setNotifications (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setUIFlag (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.getState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setCompletedMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsLocked (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setIsNew (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setMissionCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setModifier (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel.setState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyLevel — INHERITS → enum.IntEnum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficulties (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getDifficultiesType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.getIsSearchingPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setDifficulties (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel.setIsSearchingPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onSwitchLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__onUpdateDifficultyLevelsViewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__select (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateLevelStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._DifficultyView__updateMissionsStatus (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._subscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView._unsubscribe (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.DifficultyView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.addArenaIDToCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getAggregatedMissionRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getCompletedMissionsIndexByDifficulty (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getIndexes (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMission (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.getMissionsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isArenaIDInCache (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController.missionsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ILSDifficultyMissionsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.canStartSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.cancelSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.createPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.destroyUI (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getChannelController (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getFunctionalState (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPermissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntity (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getSquadManStates (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInCoolDown (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInPlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isInSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.leavePlatoon (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.setPopoverParams (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.startSearch (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitCurfewChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitErrorReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitMembersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerAdded (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerBecomeCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerEnterOrLeaveArena (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerInfoChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerNoLongerCreator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerOnlineStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerProfileVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerRolesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerStateChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayerVehDictChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitPlayersListChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRejoin (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitRosterChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSearchFlagsChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitSizeChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener.onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.IUnitListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitIntroListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__createUnitLeaveMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__getLeaveSquadBuilder (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showBuilderDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__showEventDisabledDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateQueueTypeFromUnit (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._LastStandSquadEntity__updateVehiclesWatcher (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsHandler (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createActionsValidator (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._createScheduler (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._goToHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onInventoryVehiclesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onLevelsInfoReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onServerSettingChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._onUnitMemberVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._setDifficultyLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._updateEntityType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.doBattleQueue (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getConfirmDialogMeta (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.getQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.leave (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.loadHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.setReserve (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.showDialog (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitExtraChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRemoved (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitPlayerRoleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.unit_onUnitVehiclesChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity._showUnitActionNames (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.currentQueueType (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity.prbEntity (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.LastStandSquadEntity — INHERITS → gui.prb_control.entities.base.squad.entity.SquadEntity (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.StateEnum — INHERITS → enum.Enum (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.widgets.difficulty_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.impl.lobby.widgets.difficulty_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:22Z | runtime_introspection | Read-only REPL inventory: 287 symbols and 291 relationships.
