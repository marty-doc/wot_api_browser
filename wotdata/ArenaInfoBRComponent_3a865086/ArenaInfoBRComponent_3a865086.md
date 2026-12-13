# ArenaInfoBRComponent runtime API

- Module: ArenaInfoBRComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:10Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### ArenaInfoBRComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AirDropEvent", 
    "ArenaInfoBRComponent", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "EVENT_BUS_SCOPE", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "LOG_DEBUG_DEV", 
    "List", 
    "absolute_import", 
    "dependency", 
    "functools", 
    "g_eventBus", 
    "vehicles"
  ]
}

### ArenaInfoBRComponent.AirDropEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### ArenaInfoBRComponent.ArenaInfoBRComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ArenaInfoBRComponent__guiSessionProvider", 
    "_ArenaInfoBRComponent__launch", 
    "_ArenaInfoBRComponent__showGuiMarker", 
    "_onAvatarReady", 
    "battleRoyaleComponent", 
    "notifyLaunchPosition", 
    "onLeaveWorld", 
    "set_defeatedTeams", 
    "set_isRespawnTimeFinished", 
    "set_nextDropWave"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__launch

- Kind: method
- Signature: (self, equipment, position, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__showGuiMarker

- Kind: method
- Signature: (self, equipment, position, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.battleRoyaleComponent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.notifyLaunchPosition

- Kind: method
- Signature: (self, equipmentId, position, launchTime, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_defeatedTeams

- Kind: method
- Signature: (self, _prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_isRespawnTimeFinished

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.ArenaInfoBRComponent.set_nextDropWave

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.ArenaInfoBRComponent"
}

### ArenaInfoBRComponent.CallbackDelayer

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

### ArenaInfoBRComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

### ArenaInfoBRComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

### ArenaInfoBRComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

### ArenaInfoBRComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

### ArenaInfoBRComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

### ArenaInfoBRComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.CallbackDelayer"
}

### ArenaInfoBRComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### ArenaInfoBRComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.DynamicScriptComponent"
}

### ArenaInfoBRComponent.EVENT_BUS_SCOPE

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

### ArenaInfoBRComponent.IBattleSessionProvider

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

### ArenaInfoBRComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaInfoBRComponent.IBattleSessionProvider"
}

### ArenaInfoBRComponent.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaInfoBRComponent.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaInfoBRComponent.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__launch (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent._ArenaInfoBRComponent__showGuiMarker (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.notifyLaunchPosition (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.set_defeatedTeams (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.set_isRespawnTimeFinished (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_METHOD → ArenaInfoBRComponent.ArenaInfoBRComponent.set_nextDropWave (Runtime class dictionary)
- ArenaInfoBRComponent.ArenaInfoBRComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.ArenaInfoBRComponent.battleRoyaleComponent (Runtime property descriptor)
- ArenaInfoBRComponent.ArenaInfoBRComponent — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- ArenaInfoBRComponent.ArenaInfoBRComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.destroy (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — DECLARES_METHOD → ArenaInfoBRComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- ArenaInfoBRComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_METHOD → ArenaInfoBRComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — DECLARES_PROPERTY → ArenaInfoBRComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- ArenaInfoBRComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- ArenaInfoBRComponent.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.start (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_METHOD → ArenaInfoBRComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — DECLARES_PROPERTY → ArenaInfoBRComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- ArenaInfoBRComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaInfoBRComponent.List — INHERITS → __builtin__.list (Runtime class __bases__)
- ArenaInfoBRComponent.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- ArenaInfoBRComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → CGF (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → functools (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ArenaInfoBRComponent — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:30Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 73 relationships.
