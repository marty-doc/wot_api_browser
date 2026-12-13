# gui.impl.lobby.hangar.sub_views.vehicle_params_view runtime API

- Module: gui.impl.lobby.hangar.sub_views.vehicle_params_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:14Z
- Symbols: 254
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.sub_views.vehicle_params_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "AccountSettings", 
    "CACHE_SYNC_REASON", 
    "CurrentVehicleParamsPresenter", 
    "EasyTankEquipParamsPresenter", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HIDDEN_PARAM_DEFAULTS", 
    "HangarParamContext", 
    "HighlightType", 
    "IAppLoader", 
    "IIGRController", 
    "IItemsCache", 
    "KPI", 
    "PARAM_STATE", 
    "PreviewVehicleParamsPresenter", 
    "R", 
    "RELATIVE_PARAMS", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "VehicleCompareParamsPresenter", 
    "VehicleParamGroupViewModel", 
    "VehicleParamViewModel", 
    "VehicleParamsPresenter", 
    "VehicleParamsViewModel", 
    "VehicleSkillPreviewParamsPresenter", 
    "ViewComponent", 
    "_HIGHLIGHT_TYPE_STATE_MAP", 
    "_VehicleParamsPresenterBase", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "division", 
    "formatAdditionalParameter", 
    "formatParameterValue", 
    "getGroupIcon", 
    "getMaxValue", 
    "getVehicleParameterText", 
    "hasSituationalEffect", 
    "iteritems", 
    "json", 
    "params_helper", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings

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

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CurrentVehicleParamsPresenter__onCurrentVehicleChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter._CurrentVehicleParamsPresenter__onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter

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
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getChangedVehicle", 
    "_getComparator", 
    "_getTooltipID", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "_onCacheResync", 
    "_onIgrTypeChanged"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getChangedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._onCacheResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._onIgrTypeChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "buildItem", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.BaseHangarParamContext"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext.buildItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext.getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.HighlightType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DECREASE", 
    "INCREASE", 
    "NONE", 
    "SITUATIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache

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

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.PARAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_PreviewVehicleParamsPresenter__onPreviewVehicleChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_getEvents", 
    "_getVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._PreviewVehicleParamsPresenter__onPreviewVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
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

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleCompareParamsPresenter__appLoader", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getChangedVehicle", 
    "_getComparator", 
    "_getGroupTooltipID", 
    "_getTooltipID", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "_onCacheResync", 
    "_onCurrentVehicleChanged", 
    "_onIgrTypeChanged", 
    "createToolTip"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getChangedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getGroupTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._onCacheResync

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._onCurrentVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._onIgrTypeChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getAdditionalValue", 
    "getBuffIconType", 
    "getExtraParams", 
    "getExtraParamsType", 
    "getIndicatorType", 
    "getIsOpen", 
    "getIsSituational", 
    "getParams", 
    "getParamsType", 
    "indicator", 
    "setAdditionalValue", 
    "setBuffIconType", 
    "setExtraParams", 
    "setIsOpen", 
    "setIsSituational", 
    "setParams"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_base_view_model.VehicleParamBaseViewModel"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getAdditionalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getBuffIconType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getExtraParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getExtraParamsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getIndicatorType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getIsOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getIsSituational

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getParamsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.indicator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setAdditionalValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setBuffIconType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setExtraParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setIsOpen

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setIsSituational

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getName", 
    "getParentID", 
    "setName", 
    "setParentID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_base_view_model.VehicleParamBaseViewModel"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.getParentID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.setParentID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleParamsPresenter__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getVehicle", 
    "setVehicle"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter.setVehicle

- Kind: method
- Signature: (self, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getGroups", 
    "getGroupsType", 
    "onGroupClick", 
    "setGroups"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel.getGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel.getGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel.setGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getComparator", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "updateForSkill"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter.updateForSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent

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

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "_DEFAULT_MIN_VALUE", 
    "_N_DIGITS", 
    "_VehicleParamsPresenterBase__addParam", 
    "_VehicleParamsPresenterBase__appLoader", 
    "_VehicleParamsPresenterBase__convertGroupToModel", 
    "_VehicleParamsPresenterBase__fillModel", 
    "_VehicleParamsPresenterBase__fillViewModel", 
    "_VehicleParamsPresenterBase__getHighlightType", 
    "_VehicleParamsPresenterBase__igrController", 
    "_VehicleParamsPresenterBase__itemsCache", 
    "_VehicleParamsPresenterBase__onGroupClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_clearData", 
    "_createGroupViewModel", 
    "_createIndicator", 
    "_createParam", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getComparator", 
    "_getContext", 
    "_getDefaultVehicle", 
    "_getEvents", 
    "_getGroupEnabled", 
    "_getGroupHighlight", 
    "_getIsOpened", 
    "_getLocalizedName", 
    "_getParamEnabled", 
    "_getParamTooltips", 
    "_getRoundNDigits", 
    "_getTooltipID", 
    "_getUseAnim", 
    "_getVehicle", 
    "_isAdditionalValueApproximately", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "_onCacheResync", 
    "_onIgrTypeChanged", 
    "_onLoading", 
    "_prepareData", 
    "_stockParams", 
    "_updateStockParams", 
    "comparator", 
    "createToolTip", 
    "expandedGroups", 
    "extraParams", 
    "groups", 
    "params", 
    "setContext", 
    "setExpandedGroups", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__addParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__convertGroupToModel

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__fillModel

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__fillViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__getHighlightType

- Kind: method
- Signature: (self, paramName, diffParams, paramState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__onGroupClick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._clearData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._createGroupViewModel

- Kind: method
- Signature: (self, groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._createIndicator

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._createParam

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getAdvancedParamTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getComparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getDefaultVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getGroupEnabled

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getGroupHighlight

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getIsOpened

- Kind: method
- Signature: (self, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getLocalizedName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getParamEnabled

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getParamTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getRoundNDigits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getUseAnim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._isAdditionalValueApproximately

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._isAdditionalValueEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._onIgrTypeChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._prepareData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._stockParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._updateStockParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.comparator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.expandedGroups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.extraParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.groups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.setContext

- Kind: method
- Signature: (self, context)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.setExpandedGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.formatAdditionalParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.formatParameterValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.getGroupIcon

- Kind: function
- Signature: (parameter, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.getMaxValue

- Kind: function
- Signature: (value, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.getVehicleParameterText

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.hasSituationalEffect

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.sub_views.vehicle_params_view.iteritems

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

- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter._CurrentVehicleParamsPresenter__onCurrentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getChangedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter._onIgrTypeChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.EasyTankEquipParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext.buildItem (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext.getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.HangarParamContext — INHERITS → gui.shared.tooltips.contexts.BaseHangarParamContext (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.HighlightType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController.getRoomType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController.getXPFactor (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.getDescriptionR (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.isDebuff (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.isPositive (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.name (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.situational (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.specValue (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.type (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.value (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI.vehicleTypes (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.PARAM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._PreviewVehicleParamsPresenter__onPreviewVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.PreviewVehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getChangedVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getGroupTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._onCurrentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter._onIgrTypeChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleCompareParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getAdditionalValue (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getBuffIconType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getExtraParams (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getExtraParamsType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getIndicatorType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getIsOpen (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getIsSituational (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getParams (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.getParamsType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setAdditionalValue (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setBuffIconType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setExtraParams (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setIsOpen (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setIsSituational (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.setParams (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel.indicator (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamGroupViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_base_view_model.VehicleParamBaseViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.getParentID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.setName (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel.setParentID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.hangar.sub_views.vehicle_param_base_view_model.VehicleParamBaseViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter.setVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel.getGroups (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel.getGroupsType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel.setGroups (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleParamsViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter.updateForSkill (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.VehicleSkillPreviewParamsPresenter — INHERITS → gui.impl.lobby.hangar.sub_views.vehicle_params_view.CurrentVehicleParamsPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__addParam (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__convertGroupToModel (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__fillModel (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__getHighlightType (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._VehicleParamsPresenterBase__onGroupClick (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._clearData (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._createGroupViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._createIndicator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._createParam (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getAdvancedParamTooltip (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getComparator (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getContext (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getDefaultVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getGroupEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getGroupHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getIsOpened (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getLocalizedName (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getParamEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getParamTooltips (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getRoundNDigits (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getTooltipID (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getUseAnim (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._getVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._isAdditionalValueApproximately (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._onIgrTypeChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._prepareData (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._updateStockParams (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.createToolTip (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.setContext (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.setExpandedGroups (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase._stockParams (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.comparator (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.expandedGroups (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.extraParams (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.groups (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.params (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view — IMPORTS → gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.vehicle_params_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:17Z | runtime_introspection | Read-only REPL inventory: 254 symbols and 251 relationships.
