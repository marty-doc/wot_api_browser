# vehicle_systems.components.engine_state runtime API

- Module: vehicle_systems.components.engine_state
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:23Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### vehicle_systems.components.engine_state

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "EngineLoad", 
    "EngineState", 
    "GameplayStateID", 
    "IBattleSessionProvider", 
    "IGameplayLogic", 
    "_ENGINE_START_STATE_IDS", 
    "_StateConvertor", 
    "_delayEngineStart", 
    "_getTimeToBattleStart", 
    "absolute_import", 
    "checkEngineStart", 
    "dependency", 
    "getEngineStateFromName", 
    "notifyEngineOnArenaPeriodChange", 
    "uniform"
  ]
}

### vehicle_systems.components.engine_state.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### vehicle_systems.components.engine_state.EngineLoad

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HIGH", 
    "_IDLE", 
    "_MEDIUM", 
    "_STOPPED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.engine_state.EngineState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CRITICAL", 
    "DESTROYED", 
    "NORMAL", 
    "REPAIRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.engine_state.GameplayStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ENTERING", 
    "ACCOUNT_EXITING", 
    "ACCOUNT_SHOW_GUI", 
    "AVATAR", 
    "AVATAR_ARENA_INFO", 
    "AVATAR_ARENA_LOADED", 
    "AVATAR_ENTERING", 
    "AVATAR_EXITING", 
    "AVATAR_SHOW_GUI", 
    "BATTLE", 
    "BATTLE_REPLAY", 
    "BATTLE_REPLAY_FINISHED", 
    "BATTLE_REPLAY_LOADING", 
    "BATTLE_REPLAY_NEXT", 
    "BATTLE_REPLAY_PLAYING", 
    "BATTLE_REPLAY_REWIND", 
    "BATTLE_REPLAY_STARTING", 
    "BATTLE_REPLAY_VERSION_DIFFERS", 
    "LOGIN", 
    "OFFLINE", 
    "ONLINE", 
    "PREBATTLE", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_LOADING", 
    "SERVER_REPLAY_ENTERING", 
    "SERVER_REPLAY_EXITING", 
    "SYNCHRONIZATION", 
    "WAITING_MAIN_LOOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.engine_state.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IBattleSessionProvider"
}

### vehicle_systems.components.engine_state.IGameplayLogic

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

### vehicle_systems.components.engine_state.IGameplayLogic.addOneshotObserver

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.addStateEnterBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.addStateExitBlocker

- Kind: method
- Signature: (self, stateID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.addStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByDisconnectRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByError

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByKick

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByRQ

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.postStateEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.quitFromGame

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.removeStateObserver

- Kind: method
- Signature: (self, observer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state.IGameplayLogic.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.engine_state.IGameplayLogic"
}

### vehicle_systems.components.engine_state._delayEngineStart

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.engine_state._getTimeToBattleStart

- Kind: function
- Signature: (arena)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.engine_state.checkEngineStart

- Kind: function
- Signature: (detailedEngineState, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.engine_state.getEngineStateFromName

- Kind: function
- Signature: (stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.engine_state.notifyEngineOnArenaPeriodChange

- Kind: function
- Signature: (detailedEngineState, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.engine_state.uniform

- Kind: function
- Signature: (self, a, b)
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

- vehicle_systems.components.engine_state.EngineLoad — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.EngineState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.GameplayStateID — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.engine_state.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.engine_state.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.engine_state.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.engine_state.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.engine_state.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.engine_state.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.engine_state.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.components.engine_state.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.addOneshotObserver (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.addStateEnterBlocker (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.addStateExitBlocker (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.addStateObserver (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByDisconnectRQ (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByError (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByEvent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByKick (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.goToLoginByRQ (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.postStateEvent (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.quitFromGame (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.removeStateObserver (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.start (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.stop (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — DECLARES_METHOD → vehicle_systems.components.engine_state.IGameplayLogic.tick (Runtime class dictionary)
- vehicle_systems.components.engine_state.IGameplayLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.engine_state — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.engine_state — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:23Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 57 relationships.
