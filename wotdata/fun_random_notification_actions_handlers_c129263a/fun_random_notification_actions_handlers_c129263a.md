# fun_random.notification.actions_handlers runtime API

- Module: fun_random.notification.actions_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:16Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### fun_random.notification.actions_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "FunProgressionWatcher", 
    "FunSubModesWatcher", 
    "ILobbyContext", 
    "NOTIFICATION_TYPE", 
    "NavigationDisabledActionHandler", 
    "SelectFunRandomMode", 
    "ShowFunRandomProgression", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "hasMultipleSubModes"
  ]
}

### fun_random.notification.actions_handlers.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.notification.actions_handlers.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

### fun_random.notification.actions_handlers.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

### fun_random.notification.actions_handlers.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

### fun_random.notification.actions_handlers.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunProgressionWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.getBattleSubMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.getDesiredSubMode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.getSubMode

- Kind: method
- Signature: (cls, subModeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModesStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.selectFunRandomBattle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.showCommonInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModeInfoPage

- Kind: method
- Signature: (subModesWatcher, subModeID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModesInfoPage

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.startSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSelectionListening

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSettingsListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubStatusListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.FunSubModesWatcher"
}

### fun_random.notification.actions_handlers.ILobbyContext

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

### fun_random.notification.actions_handlers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ILobbyContext"
}

### fun_random.notification.actions_handlers.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NavigationDisabledActionHandler__showMessage", 
    "_canNavigate", 
    "doAction", 
    "handleAction", 
    "prbDispatcher"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler"
  ]
}

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler.handleAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

### fun_random.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.notification.actions_handlers.NavigationDisabledActionHandler"
}

### fun_random.notification.actions_handlers.SelectFunRandomMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SelectFunRandomMode__lobbyContext", 
    "checkHeaderNavigation", 
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

### fun_random.notification.actions_handlers.SelectFunRandomMode.checkHeaderNavigation

- Kind: method
- Signature: (subModesWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

### fun_random.notification.actions_handlers.SelectFunRandomMode.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

### fun_random.notification.actions_handlers.SelectFunRandomMode.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

### fun_random.notification.actions_handlers.SelectFunRandomMode.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.SelectFunRandomMode"
}

### fun_random.notification.actions_handlers.ShowFunRandomProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getActions", 
    "getNotType"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.notification.actions_handlers.ShowFunRandomProgression.doAction

- Kind: method
- Signature: (self, model, entityID, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ShowFunRandomProgression"
}

### fun_random.notification.actions_handlers.ShowFunRandomProgression.getActions

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ShowFunRandomProgression"
}

### fun_random.notification.actions_handlers.ShowFunRandomProgression.getNotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.notification.actions_handlers.ShowFunRandomProgression"
}

### fun_random.notification.actions_handlers.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.notification.actions_handlers.hasMultipleSubModes

- Kind: function
- Signature: (defReturn=, abortAction=)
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

- fun_random.notification.actions_handlers.FunProgressionWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — DECLARES_METHOD → fun_random.notification.actions_handlers.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.notification.actions_handlers.FunSubModesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.clear (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.update (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_METHOD → fun_random.notification.actions_handlers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_PROPERTY → fun_random.notification.actions_handlers.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.notification.actions_handlers.ILobbyContext — DECLARES_PROPERTY → fun_random.notification.actions_handlers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.notification.actions_handlers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → fun_random.notification.actions_handlers.NavigationDisabledActionHandler._NavigationDisabledActionHandler__showMessage (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → fun_random.notification.actions_handlers.NavigationDisabledActionHandler._canNavigate (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → fun_random.notification.actions_handlers.NavigationDisabledActionHandler.doAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_METHOD → fun_random.notification.actions_handlers.NavigationDisabledActionHandler.handleAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler — DECLARES_PROPERTY → fun_random.notification.actions_handlers.NavigationDisabledActionHandler.prbDispatcher (Runtime property descriptor)
- fun_random.notification.actions_handlers.NavigationDisabledActionHandler — INHERITS → notification.actions_handlers.ActionHandler (Runtime class __bases__)
- fun_random.notification.actions_handlers.SelectFunRandomMode — DECLARES_METHOD → fun_random.notification.actions_handlers.SelectFunRandomMode.checkHeaderNavigation (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode — DECLARES_METHOD → fun_random.notification.actions_handlers.SelectFunRandomMode.doAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode — DECLARES_METHOD → fun_random.notification.actions_handlers.SelectFunRandomMode.getActions (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode — DECLARES_METHOD → fun_random.notification.actions_handlers.SelectFunRandomMode.getNotType (Runtime class dictionary)
- fun_random.notification.actions_handlers.SelectFunRandomMode — INHERITS → fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.notification.actions_handlers.SelectFunRandomMode — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- fun_random.notification.actions_handlers.ShowFunRandomProgression — DECLARES_METHOD → fun_random.notification.actions_handlers.ShowFunRandomProgression.doAction (Runtime class dictionary)
- fun_random.notification.actions_handlers.ShowFunRandomProgression — DECLARES_METHOD → fun_random.notification.actions_handlers.ShowFunRandomProgression.getActions (Runtime class dictionary)
- fun_random.notification.actions_handlers.ShowFunRandomProgression — DECLARES_METHOD → fun_random.notification.actions_handlers.ShowFunRandomProgression.getNotType (Runtime class dictionary)
- fun_random.notification.actions_handlers.ShowFunRandomProgression — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.notification.actions_handlers.ShowFunRandomProgression — INHERITS → notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- fun_random.notification.actions_handlers — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:34Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 74 relationships.
