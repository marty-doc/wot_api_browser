# comp7.gui.impl.lobby.entry_point_presenter runtime API

- Module: comp7.gui.impl.lobby.entry_point_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:39:01Z
- Symbols: 200
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.entry_point_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_UI_SECTION", 
    "COMP7_UMG_PROGRESSION_POINTS_SEEN", 
    "Comp7OverlapCtrlMixin", 
    "EntryPointModel", 
    "EntryPointPresenter", 
    "IComp7Controller", 
    "IGlobalListener", 
    "ProgressionTooltip", 
    "R", 
    "SeasonName", 
    "TooltipPositionerMixin", 
    "ViewComponent", 
    "absolute_import", 
    "account_settings", 
    "comp7_model_helpers", 
    "comp7_qualification_helpers", 
    "comp7_shared", 
    "dependency", 
    "getSeasonNameEnum", 
    "showComp7MetaRootTab"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings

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

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.AccountSettings"
}

### comp7.gui.impl.lobby.entry_point_presenter.COMP7_UI_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.entry_point_presenter.COMP7_UMG_PROGRESSION_POINTS_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "divisionInfo", 
    "getCurrentScore", 
    "getDivisionInfoType", 
    "getHasRankInactivity", 
    "getIsEnabled", 
    "getIsEntryPointAnimationSeen", 
    "getPrevScore", 
    "getQualificationModelType", 
    "getRank", 
    "getRankInactivityCount", 
    "getSeasonName", 
    "getTopPercentage", 
    "onAnimationEnd", 
    "onEntryPointAnimationSeen", 
    "onOpenMeta", 
    "qualificationModel", 
    "setCurrentScore", 
    "setHasRankInactivity", 
    "setIsEnabled", 
    "setIsEntryPointAnimationSeen", 
    "setPrevScore", 
    "setRank", 
    "setRankInactivityCount", 
    "setSeasonName", 
    "setTopPercentage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.divisionInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurrentScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getDivisionInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getHasRankInactivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEntryPointAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPrevScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getQualificationModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRankInactivityCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getSeasonName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getTopPercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.qualificationModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurrentScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setHasRankInactivity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEntryPointAnimationSeen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPrevScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRank

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRankInactivityCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setSeasonName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setTopPercentage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_EntryPointPresenter__comp7Controller", 
    "_EntryPointPresenter__onAnimationEnd", 
    "_EntryPointPresenter__onEntryPointAnimationSeen", 
    "_EntryPointPresenter__onOpenMetaClick", 
    "_EntryPointPresenter__updateProgressionData", 
    "_EntryPointPresenter__updateQualificationData", 
    "_EntryPointPresenter__updateRating", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_rawUpdate", 
    "_updateViewModel", 
    "createToolTipContent", 
    "getPrevUmgProgressionPointsSeen", 
    "setUmgProgressionPointsSeen", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateRating

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._updateViewModel

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.setUmgProgressionPointsSeen

- Kind: method
- Signature: (curPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller"
}

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener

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

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener"
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ProgressionTooltip__comp7Controller", 
    "_ProgressionTooltip__updateData", 
    "_ProgressionTooltip__updateProgressionData", 
    "_ProgressionTooltip__updateQualificationdata", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateProgressionData

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateQualificationdata

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

### comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip"
}

### comp7.gui.impl.lobby.entry_point_presenter.SeasonName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FIRST", 
    "SECOND", 
    "THIRD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin"
}

### comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent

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

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.entry_point_presenter.ViewComponent"
}

### comp7.gui.impl.lobby.entry_point_presenter.getSeasonNameEnum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.impl.lobby.entry_point_presenter.showComp7MetaRootTab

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

- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.Comp7OverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getDivisionInfoType (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getIsEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getPrevScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getQualificationModelType (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRank (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.getTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setCurrentScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setHasRankInactivity (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setIsEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setPrevScore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRank (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setRankInactivityCount (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setSeasonName (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.setTopPercentage (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.divisionInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel.qualificationModel (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onAnimationEnd (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onEntryPointAnimationSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__onOpenMetaClick (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateQualificationData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._EntryPointPresenter__updateRating (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._rawUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter._updateViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.getPrevUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.setUmgProgressionPointsSeen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → comp7.gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.Comp7OverlapCtrlMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.EntryPointPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateProgressionData (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._ProgressionTooltip__updateQualificationdata (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.ProgressionTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.SeasonName — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_METHOD → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — DECLARES_PROPERTY → comp7.gui.impl.lobby.entry_point_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7.gui.impl.lobby.entry_point_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.entry_point_presenter — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.account_settings (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_model_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_qualification_helpers (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter — IMPORTS → comp7.gui.impl.lobby.comp7_helpers.comp7_shared (Runtime module namespace reference)
- comp7.gui.impl.lobby.entry_point_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:01Z | runtime_introspection | Read-only REPL inventory: 200 symbols and 208 relationships.
