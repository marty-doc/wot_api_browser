# gui.impl.lobby.common.presenters.settings_presenter runtime API

- Module: gui.impl.lobby.common.presenters.settings_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:26Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.presenters.settings_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AccountSettings", 
    "SettingsModel", 
    "SettingsPresenter", 
    "ViewComponent", 
    "ViewModel", 
    "_logger", 
    "absolute_import", 
    "args2params", 
    "getmembers", 
    "logging", 
    "long", 
    "typing"
  ]
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings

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

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.AccountSettings"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getReadOnly", 
    "onUpdateSetting", 
    "setReadOnly"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.getReadOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.setReadOnly

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SettingsPresenter__Any", 
    "_SettingsPresenter__fillModel", 
    "_SettingsPresenter__onAccountSettingsUpdated", 
    "_SettingsPresenter__onUpdateSetting", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__Any

- Kind: method
- Signature: (v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated

- Kind: method
- Signature: (self, settingsKey, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onUpdateSetting

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent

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

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.settings_presenter.ViewModel"
}

### gui.impl.lobby.common.presenters.settings_presenter._logger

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

### gui.impl.lobby.common.presenters.settings_presenter.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.presenters.settings_presenter.getmembers

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.common.presenters.settings_presenter.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.getReadOnly (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsModel.setReadOnly (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__Any (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onAccountSettingsUpdated (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._SettingsPresenter__onUpdateSetting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.settings_presenter.SettingsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.settings_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.settings_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getArray (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getBool (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getMap (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getReal (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getResource (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getString (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getView (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setArray (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setBool (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setMap (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setReal (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setResource (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setString (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setValue (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setView (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel.commit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel.hold (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel.rollback (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.settings_presenter.ViewModel.transaction (Runtime class dictionary)
- gui.impl.lobby.common.presenters.settings_presenter.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter.long — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.settings_presenter — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.common.presenters.settings_presenter — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.settings_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:16Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 133 relationships.
