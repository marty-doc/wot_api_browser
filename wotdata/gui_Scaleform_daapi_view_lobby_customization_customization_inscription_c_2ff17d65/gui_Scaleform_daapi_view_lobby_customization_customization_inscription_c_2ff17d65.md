# gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:51Z
- Symbols: 293
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "AccountSettings", 
    "CUSTOMIZATION_SECTION", 
    "CallbackDelayer", 
    "CameraRelatedEvents", 
    "CustomizationInscriptionController", 
    "CustomizationInscriptionControllerMeta", 
    "EMPTY_PERSONAL_NUMBER", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "PersonalNumberComponent", 
    "READABLE_KEY_NAMES", 
    "RES_ICONS", 
    "SEASON_TYPE_TO_INFOTYPE_MAP", 
    "SOUNDS", 
    "SYSTEM_MESSAGES", 
    "SoundGroups", 
    "SystemMessages", 
    "VEHICLE_CUSTOMIZATION", 
    "_BACKSPACE_ICON_DESC", 
    "_DEFAULT_HINT_DELAY", 
    "_DEFAULT_HINT_DURATION", 
    "_DEL_ICON_DESC", 
    "_ENTER_ICON_DESC", 
    "_ENTER_NUMBER_HINT_SHOWN_FIELD", 
    "_ERROR_ICON_DESC", 
    "_PRESS_ENTER_HINT_SHOWN_FIELD", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "fitPersonalNumber", 
    "formatPersonalNumber", 
    "g_eventBus", 
    "isPersonalNumberAllowed", 
    "makeHtmlString", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CUSTOMIZATION_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_CustomizationInscriptionController__calcHintTimings", 
    "_CustomizationInscriptionController__getHintVO", 
    "_CustomizationInscriptionController__handleLobbyViewMouseEvent", 
    "_CustomizationInscriptionController__manageCamera", 
    "_CustomizationInscriptionController__onPersonalNumberCleared", 
    "_CustomizationInscriptionController__prohibitedHintShown", 
    "_CustomizationInscriptionController__showConfirmitionHint", 
    "_CustomizationInscriptionController__showEditHint", 
    "_CustomizationInscriptionController__showProhibitedHint", 
    "_CustomizationInscriptionController__showProhibitedNumberSystemMsg", 
    "_CustomizationInscriptionController__showPromptHint", 
    "_component", 
    "_currentNumber", 
    "_digitsCount", 
    "_dispose", 
    "_populate", 
    "cancel", 
    "deleteAll", 
    "finish", 
    "handleDelBtn", 
    "handleEscBtn", 
    "handleLobbyClick", 
    "hide", 
    "removeChar", 
    "sendChar", 
    "service", 
    "show", 
    "start", 
    "stop", 
    "update", 
    "visible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationInscriptionControllerMeta.CustomizationInscriptionControllerMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__calcHintTimings

- Kind: method
- Signature: (accountSettingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__getHintVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__manageCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__onPersonalNumberCleared

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__prohibitedHintShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showConfirmitionHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showEditHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showProhibitedHint

- Kind: method
- Signature: (self, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showProhibitedNumberSystemMsg

- Kind: method
- Signature: (self, item, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showPromptHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._component

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._currentNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._digitsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.deleteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.finish

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.handleDelBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.handleEscBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.handleLobbyClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.removeChar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.sendChar

- Kind: method
- Signature: (self, char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.start

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.update

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.visible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_hideS", 
    "as_invalidInscriptionS", 
    "as_showHintS", 
    "as_showS", 
    "deleteAll", 
    "finish", 
    "removeChar", 
    "sendChar"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_hideS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_invalidInscriptionS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_showHintS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_showS

- Kind: method
- Signature: (self, inscriptionLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.deleteAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.finish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.removeChar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.sendChar

- Kind: method
- Signature: (self, char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.EMPTY_PERSONAL_NUMBER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isFilled", 
    "number", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.READABLE_KEY_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "KEY_0", 
    "KEY_1", 
    "KEY_2", 
    "KEY_3", 
    "KEY_4", 
    "KEY_5", 
    "KEY_6", 
    "KEY_7", 
    "KEY_8", 
    "KEY_9", 
    "KEY_A", 
    "KEY_ABNT_C1", 
    "KEY_ABNT_C2", 
    "KEY_ADD", 
    "KEY_APOSTROPHE", 
    "KEY_APPS", 
    "KEY_AT", 
    "KEY_AX", 
    "KEY_B", 
    "KEY_BACKSLASH", 
    "KEY_BACKSPACE", 
    "KEY_C", 
    "KEY_CALCULATOR", 
    "KEY_CAPSLOCK", 
    "KEY_COLON", 
    "KEY_COMMA", 
    "KEY_CONVERT", 
    "KEY_D", 
    "KEY_DEBUG", 
    "KEY_DELETE", 
    "KEY_DOWNARROW", 
    "KEY_E", 
    "KEY_END", 
    "KEY_ENTER", 
    "KEY_ENUM", 
    "KEY_EQUALS", 
    "KEY_ESCAPE", 
    "KEY_F", 
    "KEY_F1", 
    "KEY_F10", 
    "KEY_F11", 
    "KEY_F12", 
    "KEY_F13", 
    "KEY_F14", 
    "KEY_F15", 
    "KEY_F2", 
    "KEY_F3", 
    "KEY_F4", 
    "KEY_F5", 
    "KEY_F6", 
    "KEY_F7", 
    "KEY_F8", 
    "KEY_F9", 
    "KEY_G", 
    "KEY_GRAVE", 
    "KEY_H", 
    "KEY_HOME", 
    "KEY_I", 
    "KEY_IME_CHAR", 
    "KEY_INSERT", 
    "KEY_J", 
    "KEY_JOYA", 
    "KEY_JOYALDOWN", 
    "KEY_JOYALLEFT", 
    "KEY_JOYALPUSH", 
    "KEY_JOYALRIGHT", 
    "KEY_JOYALUP", 
    "KEY_JOYARPUSH", 
    "KEY_JOYB", 
    "KEY_JOYBACK", 
    "KEY_JOYBLACK", 
    "KEY_JOYDDOWN", 
    "KEY_JOYDLEFT", 
    "KEY_JOYDRIGHT", 
    "KEY_JOYDUP", 
    "KEY_JOYLTRIGGER", 
    "KEY_JOYRTRIGGER", 
    "KEY_JOYSTART", 
    "KEY_JOYWHITE", 
    "KEY_JOYX", 
    "KEY_JOYY", 
    "KEY_K", 
    "KEY_KANA", 
    "KEY_KANJI", 
    "KEY_L", 
    "KEY_LALT", 
    "KEY_LBRACKET", 
    "KEY_LCDKB_CANCEL", 
    "KEY_LCDKB_DOWN", 
    "KEY_LCDKB_LEFT", 
    "KEY_LCDKB_MENU", 
    "KEY_LCDKB_OK", 
    "KEY_LCDKB_RIGHT", 
    "KEY_LCDKB_UP", 
    "KEY_LCONTROL", 
    "KEY_LEFTARROW", 
    "KEY_LEFTMOUSE", 
    "KEY_LSHIFT", 
    "KEY_LWIN", 
    "KEY_M", 
    "KEY_MAIL", 
    "KEY_MEDIASELECT", 
    "KEY_MEDIASTOP", 
    "KEY_MIDDLEMOUSE", 
    "KEY_MINUS", 
    "KEY_MOUSE0", 
    "KEY_MOUSE1", 
    "KEY_MOUSE2", 
    "KEY_MOUSE3", 
    "KEY_MOUSE4", 
    "KEY_MOUSE5", 
    "KEY_MOUSE6", 
    "KEY_MOUSE7", 
    "KEY_MUTE", 
    "KEY_MYCOMPUTER", 
    "KEY_N", 
    "KEY_NEXTTRACK", 
    "KEY_NOCONVERT", 
    "KEY_NONE", 
    "KEY_NONE_ALT", 
    "KEY_NUMLOCK", 
    "KEY_NUMPAD0", 
    "KEY_NUMPAD1", 
    "KEY_NUMPAD2", 
    "KEY_NUMPAD3", 
    "KEY_NUMPAD4", 
    "KEY_NUMPAD5", 
    "KEY_NUMPAD6", 
    "KEY_NUMPAD7", 
    "KEY_NUMPAD8", 
    "KEY_NUMPAD9", 
    "KEY_NUMPADCOMMA", 
    "KEY_NUMPADENTER", 
    "KEY_NUMPADEQUALS", 
    "KEY_NUMPADMINUS", 
    "KEY_NUMPADPERIOD", 
    "KEY_NUMPADSLASH", 
    "KEY_NUMPADSTAR", 
    "KEY_O", 
    "KEY_OEM_102", 
    "KEY_P", 
    "KEY_PAUSE", 
    "KEY_PERIOD", 
    "KEY_PGDN", 
    "KEY_PGUP", 
    "KEY_PLAYPAUSE", 
    "KEY_POWER", 
    "KEY_PREVTRACK", 
    "KEY_Q", 
    "KEY_R", 
    "KEY_RALT", 
    "KEY_RBRACKET", 
    "KEY_RCONTROL", 
    "KEY_RETURN", 
    "KEY_RIGHTARROW", 
    "KEY_RIGHTMOUSE", 
    "KEY_RSHIFT", 
    "KEY_RWIN", 
    "KEY_S", 
    "KEY_SCROLL", 
    "KEY_SEMICOLON", 
    "KEY_SLASH", 
    "KEY_SLEEP", 
    "KEY_SPACE", 
    "KEY_STOP", 
    "KEY_SYSRQ", 
    "KEY_T", 
    "KEY_TAB", 
    "KEY_U", 
    "KEY_UNDERLINE", 
    "KEY_UNLABELED", 
    "KEY_UPARROW", 
    "KEY_V", 
    "KEY_VOLUMEDOWN", 
    "KEY_VOLUMEUP", 
    "KEY_W", 
    "KEY_WAKE", 
    "KEY_WEBBACK", 
    "KEY_WEBFAVORITES", 
    "KEY_WEBFORWARD", 
    "KEY_WEBHOME", 
    "KEY_WEBREFRESH", 
    "KEY_WEBSEARCH", 
    "KEY_WEBSTOP", 
    "KEY_X", 
    "KEY_Y", 
    "KEY_YEN", 
    "KEY_Z", 
    "key"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.READABLE_KEY_NAMES.key

- Kind: method
- Signature: (cls, bwKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.READABLE_KEY_NAMES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SOUNDS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "APPLY", 
    "APPLY_ATTACHMENT", 
    "CHOOSE", 
    "COMMON_SOUND_SPACE", 
    "CUST_CHOICE_BACKSPACE", 
    "CUST_CHOICE_DELETE", 
    "CUST_CHOICE_ENTER", 
    "CUST_CHOICE_ESC", 
    "CUST_CHOICE_NUMBER", 
    "CUST_CHOICE_NUMBER_DENIED", 
    "CUST_CHOICE_NUMBER_OVER", 
    "CUST_TICK_OFF", 
    "CUST_TICK_ON", 
    "CUST_TICK_ON_ALL", 
    "EDIT_MODE_SWITCH_OFF", 
    "EDIT_MODE_SWITCH_ON", 
    "ENTER", 
    "EXIT", 
    "HOVER", 
    "NEW_PROGRESSIVE_DECAL", 
    "PICK", 
    "PROGRESSIVE_DECAL_COULD_BE_INSTALLED", 
    "PROGRESSIVE_DECAL_UPGRADE", 
    "PURCHASE", 
    "RELEASE", 
    "REMOVE", 
    "RTPC_STYLEINFO", 
    "SEASON_SELECT", 
    "SEASON_SELECT_DESERT", 
    "SEASON_SELECT_SUMMER", 
    "SEASON_SELECT_WINTER", 
    "SELECT", 
    "SELL", 
    "STATE_PLACE", 
    "STATE_PLACE_C11N", 
    "STATE_STYLEINFO", 
    "STATE_STYLEINFO_HIDE", 
    "STATE_STYLEINFO_SHOW", 
    "TAB_SWITCH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.all

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Kind: method
- Signature: (cls, extra, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.getWalletStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.prebattle_request_name

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_notification

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_notification_divisiontype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_warnings

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unitbrowser_errors

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11427, 
  "attribute_names": [
    "ATTACHMENT_AERIAL_ADVANCE", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING_DESCRIPTION", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_245_BP21_GB_RADAR", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_246_BP21_GB_TYPEF", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_247_BP21_GB_MARKI", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_248_BP21_GB_MARKV", 
    "ATTACHMENT_AIR_DEFENSE_SUITE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_250_BP21_J_SEARCHLIGHT", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_251_BP21_J_CANNON", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_252_BP21_J_WIRE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_253_BP21_J_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_100_WT_ELECTRICPARTS", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_101_WT_CONTAINER", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_102_WT_MILITARYBATTERIES", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_98_WT_CAMERA", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_214_LS_OPTICALDEVICE", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_215_LS_MACHINEGUNN", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_217_LS_BARRELS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_218_LS_WINCH", 
    "ATTACHMENT_ANOMALY_ARMORY", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_46_LS_TV_01", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_47_LS_TV_02", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_48_LS_BARBED_WIRE", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_49_LS_ROAD_SIGNS", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_50_LS_MIRIUM_COLLECTOR", 
    "ATTACHMENT_ANTIQUE_ODDITIES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_26_MYSTIC_MIRROR", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_27_MYSTIC_MYSTICAL_THINGS", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_28_MYSTIC_MONKEY", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_29_MYSTIC_SUITCASES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_30_MYSTIC_TELESCOPE", 
    "ATTACHMENT_ARMIESA", 
    "ATTACHMENT_ARMIESA_CUS_133_ARMIESA_MILITARYSTUFF", 
    "ATTACHMENT_ARMIESA_CUS_135_ARMIESA_PROJECTOR", 
    "ATTACHMENT_ARMIESA_CUS_57_ARMIESA_MACHINEGUN", 
    "ATTACHMENT_ARMIESA_CUS_58_ARMIESA_AMMOCRATES", 
    "ATTACHMENT_ARMIESA_CUS_60_ARMIESA_BAZOOKA", 
    "ATTACHMENT_AVIATION", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR_DESCRIPTION", 
    "ATTACHMENT_AVIATION_CUS_124_AVIATION_CAMERA", 
    "ATTACHMENT_AVIATION_CUS_125_AVIATION_BOMB", 
    "ATTACHMENT_AVIATION_CUS_126_AVIATION_TURRET", 
    "ATTACHMENT_AVIATION_CUS_127_AVIATION_PROPELLERS", 
    "ATTACHMENT_BENEDICTS_GADGETS", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_146_CS_RADAR", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_147_CS_ENIGMAMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_148_CS_RECORDINGEQUIPMENT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_149_CS_TURINGMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_37_FGM_PROJECTOR", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_38_FGM_LUGGAGE", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_39_FGM_FILTERUNIT", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_40_FGM_WINCH", 
    "ATTACHMENT_BIRTHDAY_BASH", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT_DESCRIPTION", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_104_A15_DEER_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_105_A15_SAFE", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_106_A15_CINEMA_SET", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_107_A15_TANK_BUILDER_SET", 
    "ATTACHMENT_CARNIVAL_CURIOUS", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_204_JACK_IN_THE_BOX", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_205_CIRCUS_CANNON", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_206_BUMPER_CAR", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_207_CAROUSEL_HORSE", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_208_SHOOTING_GALLERY", 
    "ATTACHMENT_CELESTIAL", 
    "ATTACHMENT_CELESTIAL_CUS_108_CELESTIAL_BANNER", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_CUS_110_CELESTIAL_CANNON", 
    "ATTACHMENT_CELESTIAL_CUS_111_CELESTIAL_CHEST", 
    "ATTACHMENT_CELESTIAL_CUS_112_CELESTIAL_XUNLEICHONG", 
    "ATTACHMENT_CELESTIAL_FLAME", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_170_LUNAR_HORSE", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_172_LUNAR_DRUMS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_173_LUNAR_DRAGON", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_174_LUNAR_TREE", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA_DESCRIPTION", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_230_CHALLENGES_TROPHY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_231_CHALLENGES_BREACH", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_232_CHALLENGES_ORDER", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_233_CHALLENGES_ARMOR", 
    "ATTACHMENT_COVERT_OPERATIONS", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR_DESCRIPTION", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_280_PM3_LASER", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_281_PM3_RIFLE", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_282_PM3_ATGW", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_283_PM3_M47", 
    "ATTACHMENT_DARK_TOWER_TROPHIES", 
    "ATTACHMENT_DARK_TOWER_TROPHIES_CUS_290_HW_MAGNETICHARPOON", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD_DESCRIPTION", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_310_DOOM_ORNAMENT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_311_CHAINGUN", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_312_DEMON_DISPOSAL_KIT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_313_MARINES_STASH", 
    "ATTACHMENT_DRAGON_VANGUARD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD_DESCRIPTION", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_13_ASIA_SHIELD_WITH_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_14_ASIA_DRAGON_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_15_ASIA_ARROW_THROWER", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_16_ASIA_BATTERING_RAM", 
    "ATTACHMENT_ECHOES_FROM_BEYOND", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_41_FGM_PHOTOGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_42_FGM_MACHINEGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_43_FGM_CANISTERS", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_44_FGM_MIRIUMCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER_DESCRIPTION", 
    "ATTACHMENT_ENGINEERS_INVENTIONS", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_93_WT_PROJECTOR", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_94_WT_ELECTRICGUN", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_95_WT_BATTERIES", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_96_WT_COPPERDEVICE", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER_DESCRIPTION", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_239_JM_CAMERA", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_240_JM_GRAMOPHONE", 
    "ATTACHMENT_

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getMapName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Kind: method
- Signature: (cls, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Kind: method
- Signature: (cls, elementType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getShortBonusName

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller._DEFAULT_HINT_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller._DEFAULT_HINT_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller._ENTER_NUMBER_HINT_SHOWN_FIELD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller._PRESS_ENTER_HINT_SHOWN_FIELD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.fitPersonalNumber

- Kind: function
- Signature: (number, digitsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.formatPersonalNumber

- Kind: function
- Signature: (number, digitsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.isPersonalNumberAllowed

- Kind: function
- Signature: (personalNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.makeHtmlString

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

- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_invalidInscriptionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_showHintS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.deleteAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.finish (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.removeChar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta.sendChar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionControllerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__calcHintTimings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__getHintVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__handleLobbyViewMouseEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__manageCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__onPersonalNumberCleared (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__prohibitedHintShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showConfirmitionHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showEditHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showProhibitedHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showProhibitedNumberSystemMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._CustomizationInscriptionController__showPromptHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.cancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.deleteAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.finish (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.handleDelBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.handleEscBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.handleLobbyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.removeChar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.sendChar (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._component (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._currentNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController._digitsCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — INHERITS → gui.Scaleform.daapi.view.meta.CustomizationInscriptionControllerMeta.CustomizationInscriptionControllerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.CustomizationInscriptionController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.READABLE_KEY_NAMES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.READABLE_KEY_NAMES.key (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.READABLE_KEY_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SOUNDS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.SYSTEM_MESSAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller.VEHICLE_CUSTOMIZATION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_inscription_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:51Z | runtime_introspection | Read-only REPL inventory: 293 symbols and 286 relationships.
