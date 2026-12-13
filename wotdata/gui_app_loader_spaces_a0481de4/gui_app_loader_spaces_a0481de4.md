# gui.app_loader.spaces runtime API

- Module: gui.app_loader.spaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:04Z
- Symbols: 240
- Resources: 0

## Runtime symbols

### gui.app_loader.spaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_KICK_REASONS", 
    "APP_NAME_SPACE", 
    "ARENA_GUI_TYPE", 
    "ApplicationStateID", 
    "BattleLoadingSpace", 
    "BattleReplay", 
    "BattleSpace", 
    "BigWorld", 
    "CloseGameLoadingMixin", 
    "CloseWindowEvent", 
    "DialogsInterface", 
    "DisconnectDialogAction", 
    "DisconnectReason", 
    "EVENT_BUS_SCOPE", 
    "GameLoadingStates", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "IGlobalSpace", 
    "IHangarSpace", 
    "ILobbyContext", 
    "ILoginManager", 
    "IReloginController", 
    "LobbySimpleEvent", 
    "LobbySpace", 
    "LoginEvent", 
    "LoginSpace", 
    "R", 
    "ReplayBattleSpace", 
    "ReplayFinishDialogAction", 
    "ReplayLoadingSpace", 
    "ReplayVersionDiffersDialogAction", 
    "ReprInjector", 
    "ShowDialogAction", 
    "ViewEventType", 
    "Waiting", 
    "WaitingSpace", 
    "_ArenaSpace", 
    "_REASON", 
    "_SPACE_ID", 
    "_acceptVersionDiffering", 
    "_disableTimeWarpInReplay", 
    "_onReplayBattleLoadingFinished", 
    "_stopBattleReplay", 
    "adisp_process", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "gameLoading", 
    "isPlayerAvatar"
  ]
}

### gui.app_loader.spaces.ACCOUNT_KICK_REASONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "BAN", 
    "BAN_RANGE", 
    "CLIENT_INACTIVE", 
    "CURFEW_BAN", 
    "DEMO_ACCOUNT_BOOTCAMP_FAILURE", 
    "DOSSIERS_UNAVAILABLE", 
    "LOGIN_TO_OTHER_GAME", 
    "NO_CONNECTION", 
    "PRIVATE_CHANNEL_IS_DISABLED", 
    "PRIVATE_CHANNEL_NAME_PROTECTION", 
    "SERVER_SHUT_DOWN", 
    "SESSION_TRACKER_KICK", 
    "SPAM_PROTECTION_DOSSIER", 
    "SPAM_PROTECTION_PDATA", 
    "SPAM_PROTECTION_SHOP", 
    "STEAM_LOGIN_NOT_ALLOWED", 
    "SYSTEM_FAILURE", 
    "UNAVAILABLE_PERIPHERY", 
    "UNKNOWN", 
    "VERSION_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.app_loader.spaces.ApplicationStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "INITIALIZED", 
    "INITIALIZING", 
    "NOT_CREATED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.BattleLoadingSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_closeGameLoading", 
    "getSpaceID", 
    "hideGUI", 
    "showGUI", 
    "updateGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.CloseGameLoadingMixin", 
    "gui.app_loader.spaces._ArenaSpace"
  ]
}

### gui.app_loader.spaces.BattleLoadingSpace._closeGameLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

### gui.app_loader.spaces.BattleLoadingSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

### gui.app_loader.spaces.BattleLoadingSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

### gui.app_loader.spaces.BattleLoadingSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

### gui.app_loader.spaces.BattleLoadingSpace.updateGUI

- Kind: method
- Signature: (self, appFactory, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleLoadingSpace"
}

### gui.app_loader.spaces.BattleSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSpaceID", 
    "showGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces._ArenaSpace"
  ]
}

### gui.app_loader.spaces.BattleSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleSpace"
}

### gui.app_loader.spaces.BattleSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.BattleSpace"
}

### gui.app_loader.spaces.CloseGameLoadingMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CloseGameLoadingMixin__cancelCallback", 
    "_CloseGameLoadingMixin__delayedWaitingHiddenHandler", 
    "_CloseGameLoadingMixin__waitingHiddenHandler", 
    "_closeGameLoading", 
    "_unsubscribe", 
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__cancelCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__delayedWaitingHiddenHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__waitingHiddenHandler

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseGameLoadingMixin._closeGameLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseGameLoadingMixin._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseGameLoadingMixin.fini

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseGameLoadingMixin.init

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.CloseGameLoadingMixin"
}

### gui.app_loader.spaces.CloseWindowEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BUY_VEHICLE_VIEW_CLOSED", 
    "ELITE_WINDOW_CLOSED", 
    "EULA_CLOSED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.app_loader.spaces.DisconnectDialogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_DisconnectDialogAction__expiryTime", 
    "_DisconnectDialogAction__kickReasonType", 
    "_DisconnectDialogAction__reason", 
    "doAction"
  ], 
  "bases": [
    "gui.app_loader.spaces.ShowDialogAction"
  ]
}

### gui.app_loader.spaces.DisconnectDialogAction.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.DisconnectDialogAction"
}

### gui.app_loader.spaces.DisconnectReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.EVENT_BUS_SCOPE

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

### gui.app_loader.spaces.GameLoadingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.app_loader.spaces.IConnectionManager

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

### gui.app_loader.spaces.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IConnectionManager"
}

### gui.app_loader.spaces.IGameplayLogic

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

### gui.app_loader.spaces.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGameplayLogic"
}

### gui.app_loader.spaces.IGlobalSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.IGlobalSpace.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.setup

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IGlobalSpace.updateGUI

- Kind: method
- Signature: (self, appFactory, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IGlobalSpace"
}

### gui.app_loader.spaces.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IHangarSpace"
}

### gui.app_loader.spaces.ILobbyContext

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

### gui.app_loader.spaces.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILobbyContext"
}

### gui.app_loader.spaces.ILoginManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addOnWgcErrorListener", 
    "checkWgcCouldRetry", 
    "clearPreferences", 
    "clearToken2Preference", 
    "fini", 
    "getAvailableSocialNetworks", 
    "getPreference", 
    "getWgcPublication", 
    "init", 
    "initiateLogin", 
    "initiateRelogin", 
    "initiateSocialLogin", 
    "isWgcSteam", 
    "onConnectionInitiated", 
    "onConnectionRejected", 
    "removeOnWgcErrorListener", 
    "servers", 
    "stopWgc", 
    "tryPrepareWGCLogin", 
    "tryWgcLogin", 
    "wgcAvailable", 
    "writePeripheryLifetime", 
    "writePreferences"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.ILoginManager.addOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.checkWgcCouldRetry

- Kind: method
- Signature: (self, loginStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.clearPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.clearToken2Preference

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.getAvailableSocialNetworks

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.getPreference

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.getWgcPublication

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.initiateLogin

- Kind: method
- Signature: (self, email, password, serverName, isSocialToken2Login, rememberUser)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.initiateRelogin

- Kind: method
- Signature: (self, login, token2, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.initiateSocialLogin

- Kind: method
- Signature: (self, socialNetworkName, serverName, rememberUser, isRegistration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.isWgcSteam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.removeOnWgcErrorListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.servers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.stopWgc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.tryPrepareWGCLogin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.tryWgcLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.wgcAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.writePeripheryLifetime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.ILoginManager.writePreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ILoginManager"
}

### gui.app_loader.spaces.IReloginController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doRelogin", 
    "isActive"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.app_loader.spaces.IReloginController.doRelogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.IReloginController"
}

### gui.app_loader.spaces.IReloginController.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.IReloginController"
}

### gui.app_loader.spaces.LobbySimpleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.app_loader.spaces.LobbySpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_disconnectStartHandler", 
    "fini", 
    "gameplay", 
    "getSpaceID", 
    "hideGUI", 
    "init", 
    "showGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.CloseGameLoadingMixin", 
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

### gui.app_loader.spaces.LobbySpace._disconnectStartHandler

- Kind: method
- Signature: (*_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

### gui.app_loader.spaces.LobbySpace.fini

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

### gui.app_loader.spaces.LobbySpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

### gui.app_loader.spaces.LobbySpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

### gui.app_loader.spaces.LobbySpace.init

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

### gui.app_loader.spaces.LobbySpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LobbySpace"
}

### gui.app_loader.spaces.LoginEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CANCEL_LGN_QUEUE", 
    "CONNECTION_FAILED", 
    "DISCONNECTION_STARTED", 
    "LOGIN_VIEW_READY"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.app_loader.spaces.LoginSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_LoginSpace__isReconnectActive", 
    "_action", 
    "_clearEntitiesAndSpaces", 
    "_doActionIfNeed", 
    "_isPlayerLoadingActive", 
    "_loadViewHandler", 
    "_loginViewReadyHandler", 
    "_onDisconnected", 
    "_onEULAClosed", 
    "_onLoginFailed", 
    "_onTryToLogin", 
    "connectionMgr", 
    "fini", 
    "getSpaceID", 
    "hangarSpace", 
    "hideGUI", 
    "init", 
    "loginManager", 
    "reloginCtrl", 
    "setup", 
    "showGUI", 
    "update", 
    "updateGUI"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

### gui.app_loader.spaces.LoginSpace._LoginSpace__isReconnectActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._clearEntitiesAndSpaces

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._doActionIfNeed

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._loginViewReadyHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._onDisconnected

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._onEULAClosed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._onLoginFailed

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace._onTryToLogin

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.setup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.LoginSpace.updateGUI

- Kind: method
- Signature: (self, appFactory, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.LoginSpace"
}

### gui.app_loader.spaces.ReplayBattleSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "hideGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.BattleSpace"
  ]
}

### gui.app_loader.spaces.ReplayBattleSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReplayBattleSpace"
}

### gui.app_loader.spaces.ReplayFinishDialogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "doAction", 
    "getAppNS"
  ], 
  "bases": [
    "gui.app_loader.spaces.ShowDialogAction"
  ]
}

### gui.app_loader.spaces.ReplayFinishDialogAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReplayFinishDialogAction"
}

### gui.app_loader.spaces.ReplayFinishDialogAction.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReplayFinishDialogAction"
}

### gui.app_loader.spaces.ReplayLoadingSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "hideGUI", 
    "showGUI"
  ], 
  "bases": [
    "gui.app_loader.spaces.BattleLoadingSpace"
  ]
}

### gui.app_loader.spaces.ReplayLoadingSpace.hideGUI

- Kind: method
- Signature: (self, appFactory, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReplayLoadingSpace"
}

### gui.app_loader.spaces.ReplayLoadingSpace.showGUI

- Kind: method
- Signature: (self, appFactory, appNS, appState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReplayLoadingSpace"
}

### gui.app_loader.spaces.ReplayVersionDiffersDialogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "doAction"
  ], 
  "bases": [
    "gui.app_loader.spaces.ShowDialogAction"
  ]
}

### gui.app_loader.spaces.ReplayVersionDiffersDialogAction.doAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReplayVersionDiffersDialogAction"
}

### gui.app_loader.spaces.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReprInjector"
}

### gui.app_loader.spaces.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ReprInjector"
}

### gui.app_loader.spaces.ShowDialogAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "doAction", 
    "getAppNS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.ShowDialogAction.doAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ShowDialogAction"
}

### gui.app_loader.spaces.ShowDialogAction.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.ShowDialogAction"
}

### gui.app_loader.spaces.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DESTROY_GUI_IMPL_VIEW", 
    "DESTROY_VIEW", 
    "LOAD_GUI_IMPL_VIEW", 
    "LOAD_VIEW", 
    "LOAD_VIEWS_CHAIN", 
    "PRELOAD_VIEW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.app_loader.spaces.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.Waiting"
}

### gui.app_loader.spaces.WaitingSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getSpaceID"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

### gui.app_loader.spaces.WaitingSpace.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.app_loader.spaces.WaitingSpace"
}

### gui.app_loader.spaces._ArenaSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_arenaGuiType"
  ], 
  "bases": [
    "skeletons.gui.app_loader.IGlobalSpace"
  ]
}

### gui.app_loader.spaces._REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "EVENT", 
    "KICK", 
    "REQUEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces._SPACE_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.app_loader.spaces._acceptVersionDiffering

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.app_loader.spaces._disableTimeWarpInReplay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.app_loader.spaces._onReplayBattleLoadingFinished

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.app_loader.spaces._stopBattleReplay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.app_loader.spaces.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.app_loader.spaces.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.app_loader.spaces.isPlayerAvatar

- Kind: function
- Signature: ()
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

- gui.app_loader.spaces.ACCOUNT_KICK_REASONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ApplicationStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.BattleLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleLoadingSpace._closeGameLoading (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleLoadingSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleLoadingSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleLoadingSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleLoadingSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleLoadingSpace — INHERITS → gui.app_loader.spaces.CloseGameLoadingMixin (Runtime class __bases__)
- gui.app_loader.spaces.BattleLoadingSpace — INHERITS → gui.app_loader.spaces._ArenaSpace (Runtime class __bases__)
- gui.app_loader.spaces.BattleSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.BattleSpace — DECLARES_METHOD → gui.app_loader.spaces.BattleSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.BattleSpace — INHERITS → gui.app_loader.spaces._ArenaSpace (Runtime class __bases__)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__cancelCallback (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__delayedWaitingHiddenHandler (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin._CloseGameLoadingMixin__waitingHiddenHandler (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin._closeGameLoading (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin._unsubscribe (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin.fini (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — DECLARES_METHOD → gui.app_loader.spaces.CloseGameLoadingMixin.init (Runtime class dictionary)
- gui.app_loader.spaces.CloseGameLoadingMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.CloseWindowEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.app_loader.spaces.DisconnectDialogAction — DECLARES_METHOD → gui.app_loader.spaces.DisconnectDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.DisconnectDialogAction — INHERITS → gui.app_loader.spaces.ShowDialogAction (Runtime class __bases__)
- gui.app_loader.spaces.DisconnectReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.app_loader.spaces.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.disconnect (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.isConnected (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_METHOD → gui.app_loader.spaces.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.areaID (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.databaseID (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.loginName (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — DECLARES_PROPERTY → gui.app_loader.spaces.IConnectionManager.url (Runtime property descriptor)
- gui.app_loader.spaces.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.addStateObserver (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.postStateEvent (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.quitFromGame (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.start (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.stop (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — DECLARES_METHOD → gui.app_loader.spaces.IGameplayLogic.tick (Runtime class dictionary)
- gui.app_loader.spaces.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.fini (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.init (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.setup (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.update (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — DECLARES_METHOD → gui.app_loader.spaces.IGlobalSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.spaces.IGlobalSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.destroy (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.init (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_METHOD → gui.app_loader.spaces.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.inited (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.isPremium (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.space (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.spaceID (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.spacePath (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — DECLARES_PROPERTY → gui.app_loader.spaces.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.app_loader.spaces.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.clear (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.update (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_METHOD → gui.app_loader.spaces.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.app_loader.spaces.ILobbyContext — DECLARES_PROPERTY → gui.app_loader.spaces.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.app_loader.spaces.ILobbyContext — DECLARES_PROPERTY → gui.app_loader.spaces.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.app_loader.spaces.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.addOnWgcErrorListener (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.checkWgcCouldRetry (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.clearPreferences (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.clearToken2Preference (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.fini (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.getAvailableSocialNetworks (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.getPreference (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.getWgcPublication (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.init (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.initiateLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.initiateRelogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.initiateSocialLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.removeOnWgcErrorListener (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.stopWgc (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.tryPrepareWGCLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.tryWgcLogin (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.writePeripheryLifetime (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_METHOD → gui.app_loader.spaces.ILoginManager.writePreferences (Runtime class dictionary)
- gui.app_loader.spaces.ILoginManager — DECLARES_PROPERTY → gui.app_loader.spaces.ILoginManager.isWgcSteam (Runtime property descriptor)
- gui.app_loader.spaces.ILoginManager — DECLARES_PROPERTY → gui.app_loader.spaces.ILoginManager.servers (Runtime property descriptor)
- gui.app_loader.spaces.ILoginManager — DECLARES_PROPERTY → gui.app_loader.spaces.ILoginManager.wgcAvailable (Runtime property descriptor)
- gui.app_loader.spaces.ILoginManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.IReloginController — DECLARES_METHOD → gui.app_loader.spaces.IReloginController.doRelogin (Runtime class dictionary)
- gui.app_loader.spaces.IReloginController — DECLARES_PROPERTY → gui.app_loader.spaces.IReloginController.isActive (Runtime property descriptor)
- gui.app_loader.spaces.IReloginController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.app_loader.spaces.LobbySimpleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.app_loader.spaces.LobbySpace — DECLARES_METHOD → gui.app_loader.spaces.LobbySpace._disconnectStartHandler (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace — DECLARES_METHOD → gui.app_loader.spaces.LobbySpace.fini (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace — DECLARES_METHOD → gui.app_loader.spaces.LobbySpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace — DECLARES_METHOD → gui.app_loader.spaces.LobbySpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace — DECLARES_METHOD → gui.app_loader.spaces.LobbySpace.init (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace — DECLARES_METHOD → gui.app_loader.spaces.LobbySpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.LobbySpace — INHERITS → gui.app_loader.spaces.CloseGameLoadingMixin (Runtime class __bases__)
- gui.app_loader.spaces.LobbySpace — INHERITS → skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.LoginEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._clearEntitiesAndSpaces (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._doActionIfNeed (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._loadViewHandler (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._loginViewReadyHandler (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._onDisconnected (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._onEULAClosed (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._onLoginFailed (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace._onTryToLogin (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.fini (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.init (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.setup (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.update (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_METHOD → gui.app_loader.spaces.LoginSpace.updateGUI (Runtime class dictionary)
- gui.app_loader.spaces.LoginSpace — DECLARES_PROPERTY → gui.app_loader.spaces.LoginSpace._LoginSpace__isReconnectActive (Runtime property descriptor)
- gui.app_loader.spaces.LoginSpace — INHERITS → skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.ReplayBattleSpace — DECLARES_METHOD → gui.app_loader.spaces.ReplayBattleSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.ReplayBattleSpace — INHERITS → gui.app_loader.spaces.BattleSpace (Runtime class __bases__)
- gui.app_loader.spaces.ReplayFinishDialogAction — DECLARES_METHOD → gui.app_loader.spaces.ReplayFinishDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.ReplayFinishDialogAction — DECLARES_METHOD → gui.app_loader.spaces.ReplayFinishDialogAction.getAppNS (Runtime class dictionary)
- gui.app_loader.spaces.ReplayFinishDialogAction — INHERITS → gui.app_loader.spaces.ShowDialogAction (Runtime class __bases__)
- gui.app_loader.spaces.ReplayLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.ReplayLoadingSpace.hideGUI (Runtime class dictionary)
- gui.app_loader.spaces.ReplayLoadingSpace — DECLARES_METHOD → gui.app_loader.spaces.ReplayLoadingSpace.showGUI (Runtime class dictionary)
- gui.app_loader.spaces.ReplayLoadingSpace — INHERITS → gui.app_loader.spaces.BattleLoadingSpace (Runtime class __bases__)
- gui.app_loader.spaces.ReplayVersionDiffersDialogAction — DECLARES_METHOD → gui.app_loader.spaces.ReplayVersionDiffersDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.ReplayVersionDiffersDialogAction — INHERITS → gui.app_loader.spaces.ShowDialogAction (Runtime class __bases__)
- gui.app_loader.spaces.ReprInjector — DECLARES_METHOD → gui.app_loader.spaces.ReprInjector.simple (Runtime class dictionary)
- gui.app_loader.spaces.ReprInjector — DECLARES_METHOD → gui.app_loader.spaces.ReprInjector.withParent (Runtime class dictionary)
- gui.app_loader.spaces.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ShowDialogAction — DECLARES_METHOD → gui.app_loader.spaces.ShowDialogAction.doAction (Runtime class dictionary)
- gui.app_loader.spaces.ShowDialogAction — DECLARES_METHOD → gui.app_loader.spaces.ShowDialogAction.getAppNS (Runtime class dictionary)
- gui.app_loader.spaces.ShowDialogAction — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.app_loader.spaces.WaitingSpace — DECLARES_METHOD → gui.app_loader.spaces.WaitingSpace.getSpaceID (Runtime class dictionary)
- gui.app_loader.spaces.WaitingSpace — INHERITS → skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.cancelCallback (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.close (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.getWaiting (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.getWaitingView (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.hide (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.isOpened (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.isResumeLocked (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.isSuspended (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.isVisible (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.resume (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.rollback (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.show (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.snapshort (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — DECLARES_METHOD → gui.app_loader.spaces.Waiting.suspend (Runtime class dictionary)
- gui.app_loader.spaces.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces._ArenaSpace — INHERITS → skeletons.gui.app_loader.IGlobalSpace (Runtime class __bases__)
- gui.app_loader.spaces._REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces._SPACE_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.app_loader.spaces — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.app_loader.spaces — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.app_loader.spaces — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.app_loader.spaces — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui.app_loader.spaces — IMPORTS → gui.game_loading.loading (Runtime module namespace reference)
- gui.app_loader.spaces — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:44Z | runtime_introspection | Read-only REPL inventory: 240 symbols and 240 relationships.
