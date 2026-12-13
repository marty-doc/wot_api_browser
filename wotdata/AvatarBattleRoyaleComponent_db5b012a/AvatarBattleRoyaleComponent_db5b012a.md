# AvatarBattleRoyaleComponent runtime API

- Module: AvatarBattleRoyaleComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:34Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### AvatarBattleRoyaleComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AvatarBattleRoyaleComponent", 
    "BattleReplay", 
    "BigWorld", 
    "EventsSubscriber", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "g_replayEvents"
  ]
}

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AvatarBattleRoyaleComponent__onTimeWarpFinish", 
    "_AvatarBattleRoyaleComponent__onTimeWarpStart", 
    "onLeaveWorld", 
    "sessionProvider", 
    "set_playerPlace"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "Event.EventsSubscriber"
  ]
}

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpFinish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

### AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.set_playerPlace

- Kind: method
- Signature: (self, _prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent"
}

### AvatarBattleRoyaleComponent.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarBattleRoyaleComponent.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

### AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

### AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

### AvatarBattleRoyaleComponent.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.EventsSubscriber"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider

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

### AvatarBattleRoyaleComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarBattleRoyaleComponent.IBattleSessionProvider"
}

### AvatarBattleRoyaleComponent.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent — DECLARES_METHOD → AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpFinish (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent — DECLARES_METHOD → AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent._AvatarBattleRoyaleComponent__onTimeWarpStart (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent — DECLARES_METHOD → AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.onLeaveWorld (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent — DECLARES_METHOD → AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent.set_playerPlace (Runtime class dictionary)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarBattleRoyaleComponent.AvatarBattleRoyaleComponent — INHERITS → Event.EventsSubscriber (Runtime class __bases__)
- AvatarBattleRoyaleComponent.EventsSubscriber — DECLARES_METHOD → AvatarBattleRoyaleComponent.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber — DECLARES_METHOD → AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber — DECLARES_METHOD → AvatarBattleRoyaleComponent.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber — DECLARES_METHOD → AvatarBattleRoyaleComponent.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- AvatarBattleRoyaleComponent.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_METHOD → AvatarBattleRoyaleComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_PROPERTY → AvatarBattleRoyaleComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_PROPERTY → AvatarBattleRoyaleComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_PROPERTY → AvatarBattleRoyaleComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_PROPERTY → AvatarBattleRoyaleComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_PROPERTY → AvatarBattleRoyaleComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — DECLARES_PROPERTY → AvatarBattleRoyaleComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarBattleRoyaleComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarBattleRoyaleComponent — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- AvatarBattleRoyaleComponent — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarBattleRoyaleComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarBattleRoyaleComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:34Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 51 relationships.
