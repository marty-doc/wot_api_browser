# game runtime API

- Module: game
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:22Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### game

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "Account", 
    "AreaDestructibles", 
    "BigWorld", 
    "CommandMapping", 
    "GUI", 
    "IConnectionManager", 
    "IGameplayLogic", 
    "Input", 
    "InputHandler", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_NOTE", 
    "LightingGenerationMode", 
    "MessengerEntry", 
    "MusicControllerWWISE", 
    "OfflineMode", 
    "RSSDownloader", 
    "ServiceLocator", 
    "Settings", 
    "SoundGroups", 
    "TriggersManager", 
    "VOIP", 
    "WebBrowser", 
    "abort", 
    "absolute_import", 
    "addChatMsg", 
    "autoFlushPythonLog", 
    "checkBotNet", 
    "constants", 
    "convertKeyEvent", 
    "convertMouseEvent", 
    "dependency", 
    "dialogs", 
    "expandMacros", 
    "fini", 
    "functools", 
    "g_critMemHandler", 
    "g_keyEventHandlers", 
    "g_mouseEventHandlers", 
    "g_replayCtrl", 
    "g_systemEvents", 
    "gameLoading", 
    "getAuthRealm", 
    "gui_personality", 
    "handleAxisEvent", 
    "handleInputLangChangeEvent", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "init", 
    "locale", 
    "log", 
    "onBeforeSend", 
    "onCameraChange", 
    "onChangeEnvironments", 
    "onConnected", 
    "onDisconnected", 
    "onFini", 
    "onGeometryMapped", 
    "onLoginToCellFailed", 
    "onMemoryCritical", 
    "onRecreateDevice", 
    "onRepeatKeyEvent", 
    "onStreamComplete", 
    "pdc", 
    "pickle", 
    "print_function", 
    "requestQuit", 
    "services_config", 
    "start", 
    "sys", 
    "typing", 
    "wg_async", 
    "wg_await", 
    "wg_onChunkLoad", 
    "wg_onChunkLoose", 
    "wg_playModuleDestructionAnimation", 
    "zlib"
  ]
}

### game.IConnectionManager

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

### game.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IConnectionManager"
}

### game.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game.IConnectionManager"
}

### game.IGameplayLogic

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

### game.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game.IGameplayLogic"
}

### game.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.ServiceLocator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "connectionMgr", 
    "gameplay"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### game.abort

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.addChatMsg

- Kind: function
- Signature: (*msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.autoFlushPythonLog

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.checkBotNet

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.convertKeyEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.convertMouseEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.expandMacros

- Kind: function
- Signature: (line)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.g_critMemHandler

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_MemoryCriticalController__loweredSettings", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__selfCheckInProgress", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onMemCrit", 
      "type": "Event.Event"
    }, 
    {
      "name": "_MemoryCriticalController__messages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_MemoryCriticalController__needReboot", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_memoryLogger", 
      "type": "uilogging.performance.critical.loggers.MemoryCriticalLogger"
    }
  ], 
  "class": "MemoryCriticalController.MemoryCriticalController"
}

### game.g_replayCtrl

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    {
      "name": "_BattleReplay__replayCtrl", 
      "type": "BigWorld.WGReplayController"
    }, 
    {
      "name": "_BattleReplay__cameraMatrixBeforeRewind", 
      "type": "Math.Matrix"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiersStr", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__updateGunOnTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__warpTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "onCommandReceived", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__playerDatabaseID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__wasKillCamActived", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedModifiers", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_BattleReplay__fileName", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__playList", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_BattleReplay__lastObservedVehicleID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__isAutoRecordingEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__equipmentId", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__isFinished", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onAmmoSettingChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "onStopped", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__previousPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "replayTimeout", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__playbackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__aoi", 
      "type": "BattleReplay.SimulatedAoI"
    }, 
    {
      "name": "_BattleReplay__isChatPlaybackEnabled", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__quitAfterStop", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__gunWasLockedBeforePause", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__enableTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isFinishAfterKillCamEnds", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onServerAimChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_BattleReplay__arenaPeriod", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__arenaStartTime", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__savedPlaybackSpeedIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BattleReplay__replayDir", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_BattleReplay__serverSettings", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_BattleReplay__rewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isMenuShowed", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__isPlayingPlayList", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_BattleReplay__ctrlModeBeforeRewind", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__originalPickleLoads", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_BattleReplay__settings", 
      "type": "ResMgr.DataSection"
    }, 
    {
      "name": "_BattleReplay__isVehicleChanging", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "BattleReplay.BattleReplay"
}

### game.g_systemEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "onDependencyConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onFestivityConfigReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDependenciesReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBeforeSend", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "system_events.SystemEvents"
}

### game.getAuthRealm

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.handleAxisEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.handleInputLangChangeEvent

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.handleKeyEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.handleMouseEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.init

- Kind: function
- Signature: (scriptConfig, engineConfig, userPreferences)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onBeforeSend

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onCameraChange

- Kind: function
- Signature: (oldCamera)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onChangeEnvironments

- Kind: function
- Signature: (inside)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onConnected

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onDisconnected

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onFini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onGeometryMapped

- Kind: function
- Signature: (spaceID, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onLoginToCellFailed

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onMemoryCritical

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onRecreateDevice

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onRepeatKeyEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.onStreamComplete

- Kind: function
- Signature: (streamID, desc, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.requestQuit

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.start

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.wg_onChunkLoad

- Kind: function
- Signature: (spaceID, chunkID, numDestructibles, isOutside)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.wg_onChunkLoose

- Kind: function
- Signature: (spaceID, chunkID, isOutside)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game.wg_playModuleDestructionAnimation

- Kind: function
- Signature: (chunkID, destrIndex, moduleIndex, isShotDamage, isHavokSpawnedDestructibles)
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

- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.disconnect (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.initiateConnection (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.isConnected (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.isDisconnected (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.isStandalone (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.setLastLogin (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- game.IConnectionManager — DECLARES_METHOD → game.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.areaID (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.availableHosts (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.connectionMethod (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.databaseID (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.lastLoginName (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.loginName (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.peripheryID (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.serverUserName (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- game.IConnectionManager — DECLARES_PROPERTY → game.IConnectionManager.url (Runtime property descriptor)
- game.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.addStateObserver (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.postStateEvent (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.quitFromGame (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.start (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.stop (Runtime class dictionary)
- game.IGameplayLogic — DECLARES_METHOD → game.IGameplayLogic.tick (Runtime class dictionary)
- game.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- game.ServiceLocator — INHERITS → __builtin__.object (Runtime class __bases__)
- game — EXPOSES_RUNTIME_INSTANCE → BattleReplay.BattleReplay (Instance found in module global namespace)
- game — EXPOSES_RUNTIME_INSTANCE → MemoryCriticalController.MemoryCriticalController (Instance found in module global namespace)
- game — EXPOSES_RUNTIME_INSTANCE → system_events.SystemEvents (Instance found in module global namespace)
- game — IMPORTS → Account (Runtime module namespace reference)
- game — IMPORTS → AreaDestructibles (Runtime module namespace reference)
- game — IMPORTS → BigWorld (Runtime module namespace reference)
- game — IMPORTS → CommandMapping (Runtime module namespace reference)
- game — IMPORTS → GUI (Runtime module namespace reference)
- game — IMPORTS → Input (Runtime module namespace reference)
- game — IMPORTS → MusicControllerWWISE (Runtime module namespace reference)
- game — IMPORTS → Settings (Runtime module namespace reference)
- game — IMPORTS → SoundGroups (Runtime module namespace reference)
- game — IMPORTS → TriggersManager (Runtime module namespace reference)
- game — IMPORTS → VOIP (Runtime module namespace reference)
- game — IMPORTS → WebBrowser (Runtime module namespace reference)
- game — IMPORTS → constants (Runtime module namespace reference)
- game — IMPORTS → functools (Runtime module namespace reference)
- game — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- game — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- game — IMPORTS → gui.game_loading.loading (Runtime module namespace reference)
- game — IMPORTS → gui.impl.dialogs.dialogs (Runtime module namespace reference)
- game — IMPORTS → gui.shared.personality (Runtime module namespace reference)
- game — IMPORTS → helpers.LightingGenerationMode (Runtime module namespace reference)
- game — IMPORTS → helpers.OfflineMode (Runtime module namespace reference)
- game — IMPORTS → helpers.RSSDownloader (Runtime module namespace reference)
- game — IMPORTS → helpers.dependency (Runtime module namespace reference)
- game — IMPORTS → helpers.log (Runtime module namespace reference)
- game — IMPORTS → locale (Runtime module namespace reference)
- game — IMPORTS → messenger.MessengerEntry (Runtime module namespace reference)
- game — IMPORTS → persistent_data_cache (Runtime module namespace reference)
- game — IMPORTS → services_config (Runtime module namespace reference)
- game — IMPORTS → sys (Runtime module namespace reference)
- game — IMPORTS → typing (Runtime module namespace reference)
- game — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:47Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 74 relationships.
- 2026-12-13T12:18:22Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 74 relationships.
