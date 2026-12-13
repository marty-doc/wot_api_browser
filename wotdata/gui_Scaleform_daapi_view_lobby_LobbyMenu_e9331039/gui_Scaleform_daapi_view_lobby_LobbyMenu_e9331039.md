# gui.Scaleform.daapi.view.lobby.LobbyMenu runtime API

- Module: gui.Scaleform.daapi.view.lobby.LobbyMenu
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:16Z
- Symbols: 306
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.LobbyMenu

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "AccountSettings", 
    "BigWorld", 
    "DIALOG_BUTTON_ID", 
    "DialogsInterface", 
    "EVENT_BUS_SCOPE", 
    "GLOBAL_FLAG", 
    "GUI_SETTINGS", 
    "IGameplayLogic", 
    "IGuiLoader", 
    "ILobbyContext", 
    "IManualController", 
    "IPromoController", 
    "LOBBY_MENU_MANUAL_TRIGGER_SHOWN", 
    "LobbyMenu", 
    "LobbyMenuMeta", 
    "LobbySubViewEnv", 
    "MENU_CONSTANTS", 
    "R", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "constants", 
    "dependency", 
    "dialogs", 
    "event_dispatcher", 
    "events", 
    "g_eventBus", 
    "getCountNewSettings", 
    "getFullClientVersion", 
    "getTutorialGlobalStorage", 
    "icons", 
    "prbEntityProperty", 
    "showHangar", 
    "text_styles", 
    "viewitems", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.GLOBAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.GUI_SETTINGS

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addOneshotObserver", 
    "addStateEnterBlocker", 
    "addStateExitBlocker", 
    "addStateObserver", 
    "goToLoginByDisconnectRQ", 
    "goToLoginByError", 
    "goToLoginByEvent", 
    "goToLoginByKick", 
    "goToLoginByRQ", 
    "postStateEvent", 
    "quitFromGame", 
    "removeStateObserver", 
    "start", 
    "stop", 
    "tick"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getNewContentCount", 
    "getView", 
    "isActivated", 
    "pageFilter", 
    "show"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getNewContentCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.isActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.pageFilter

- Kind: method
- Signature: (self, pageType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getPromoCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getUrlWithAuthParams

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isPromoOpen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isTeaserOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setNewTeaserData

- Kind: method
- Signature: (self, teaserData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setUnreadPromoCount

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showFieldPost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showLastTeaserPromo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showPromo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.subscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.unsubscribePresenter

- Kind: method
- Signature: (self, presentCb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LOBBY_MENU_MANUAL_TRIGGER_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_LobbyMenu__addListeners", 
    "_LobbyMenu__isInQueue", 
    "_LobbyMenu__onServerSettingChanged", 
    "_LobbyMenu__removeListeners", 
    "_LobbyMenu__setPostButtonsIcons", 
    "_LobbyMenu__showLobbyMenu", 
    "_LobbyMenu__updateManualBtn", 
    "_LobbyMenu__updateNewSettingsCount", 
    "_LobbyMenu__updatePostButton", 
    "_LobbyMenu__updateUIState", 
    "_LobbyMenu__updateVersionState", 
    "_dispose", 
    "_populate", 
    "cancelClick", 
    "gameplay", 
    "gui", 
    "lobbyContext", 
    "logoffClick", 
    "manualClick", 
    "manualController", 
    "onCounterNeedUpdate", 
    "onEscapePress", 
    "onWindowClose", 
    "postClick", 
    "prbEntity", 
    "promo", 
    "quitClick", 
    "refuseTraining", 
    "settingsClick", 
    "showLegal", 
    "toReportContent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LobbyMenuMeta.LobbyMenuMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__setPostButtonsIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__showLobbyMenu

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateManualBtn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateNewSettingsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updatePostButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateUIState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateVersionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.cancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.logoffClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.manualClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onCounterNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.postClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.quitClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.refuseTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.settingsClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.showLegal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.toReportContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "as_removeCounterS", 
    "as_setCopyrightS", 
    "as_setCounterS", 
    "as_setManualButtonIconS", 
    "as_setMenuStateS", 
    "as_setPostButtonIconsS", 
    "as_setPostButtonVisibleS", 
    "as_setVersionMessageS", 
    "as_showManualButtonS", 
    "as_showVersionS", 
    "cancelClick", 
    "logoffClick", 
    "manualClick", 
    "onCounterNeedUpdate", 
    "onEscapePress", 
    "postClick", 
    "quitClick", 
    "refuseTraining", 
    "settingsClick", 
    "showLegal", 
    "toReportContent"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_removeCounterS

- Kind: method
- Signature: (self, counters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCopyrightS

- Kind: method
- Signature: (self, copyrightVal, reportContent, legalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCounterS

- Kind: method
- Signature: (self, counters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setManualButtonIconS

- Kind: method
- Signature: (self, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setMenuStateS

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonIconsS

- Kind: method
- Signature: (self, iconClose, iconOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonVisibleS

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setVersionMessageS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showManualButtonS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showVersionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.cancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.logoffClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.manualClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onCounterNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.postClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.quitClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.refuseTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.settingsClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.showLegal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.toReportContent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbySubViewEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.MENU_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_HIDE_ALL", 
    "STATE_HIDE_SERVER_STATS_ITEM", 
    "STATE_SHOW_ALL", 
    "STATE_SHOW_SERVER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.getCountNewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.getFullClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.getTutorialGlobalStorage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.prbEntityProperty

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

### gui.Scaleform.daapi.view.lobby.LobbyMenu.showHangar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.LobbyMenu.wg_await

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

- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.GLOBAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic.tick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getNewContentCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.getView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.isActivated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.pageFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IManualController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getPromoCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isTeaserOpen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setNewTeaserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showFieldPost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.showPromo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.subscribePresenter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.unsubscribePresenter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController.isPromoOpen (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.IPromoController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_removeCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCopyrightS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setManualButtonIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setMenuStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonIconsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setPostButtonVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_setVersionMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showManualButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.as_showVersionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.logoffClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.manualClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.postClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.quitClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.refuseTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.showLegal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta.toReportContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenuMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__addListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__isInQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__removeListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__setPostButtonsIcons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__showLobbyMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateManualBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateNewSettingsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updatePostButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateUIState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._LobbyMenu__updateVersionState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.logoffClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.manualClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.postClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.quitClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.refuseTraining (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.showLegal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.toReportContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbyMenu — INHERITS → gui.Scaleform.daapi.view.meta.LobbyMenuMeta.LobbyMenuMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.LobbySubViewEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.MENU_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.LobbyMenu — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:16Z | runtime_introspection | Read-only REPL inventory: 306 symbols and 306 relationships.
