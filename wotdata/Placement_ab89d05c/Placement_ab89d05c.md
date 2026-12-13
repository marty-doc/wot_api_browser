# Placement runtime API

- Module: Placement
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:19Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### Placement

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AirDropEvent", 
    "AirdropType", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "IPlacementHandler", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "Placement", 
    "_AirDropCmpHandler", 
    "_AirdropBotHandler", 
    "_AirdropLootHandler", 
    "_TYPE_TO_PLACEMENT", 
    "absolute_import", 
    "dependency", 
    "g_eventBus"
  ]
}

### Placement.AirDropEvent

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

### Placement.AirdropType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Placement.EVENT_BUS_SCOPE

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

### Placement.IBattleSessionProvider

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

### Placement.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IBattleSessionProvider"
}

### Placement.IPlacementHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onCreated", 
    "onDestroyed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Placement.IPlacementHandler.onCreated

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IPlacementHandler"
}

### Placement.IPlacementHandler.onDestroyed

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.IPlacementHandler"
}

### Placement.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Placement.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Placement.Placement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Placement.Placement.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.Placement"
}

### Placement.Placement.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement.Placement"
}

### Placement._AirDropCmpHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AirDropCmpHandler__CMP_NAME", 
    "_AirDropCmpHandler__guiSessionProvider", 
    "_getAirdropCmp"
  ], 
  "bases": [
    "Placement.IPlacementHandler"
  ]
}

### Placement._AirDropCmpHandler._getAirdropCmp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirDropCmpHandler"
}

### Placement._AirdropBotHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onCreated"
  ], 
  "bases": [
    "Placement._AirDropCmpHandler"
  ]
}

### Placement._AirdropBotHandler.onCreated

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirdropBotHandler"
}

### Placement._AirdropLootHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onCreated", 
    "onDestroyed"
  ], 
  "bases": [
    "Placement._AirDropCmpHandler"
  ]
}

### Placement._AirdropLootHandler.onCreated

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirdropLootHandler"
}

### Placement._AirdropLootHandler.onDestroyed

- Kind: method
- Signature: (self, placement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Placement._AirdropLootHandler"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Placement.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- Placement.AirdropType — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.exit (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.start (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.stop (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_METHOD → Placement.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.invitations (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Placement.IBattleSessionProvider — DECLARES_PROPERTY → Placement.IBattleSessionProvider.shared (Runtime property descriptor)
- Placement.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.IPlacementHandler — DECLARES_METHOD → Placement.IPlacementHandler.onCreated (Runtime class dictionary)
- Placement.IPlacementHandler — DECLARES_METHOD → Placement.IPlacementHandler.onDestroyed (Runtime class dictionary)
- Placement.IPlacementHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- Placement.Placement — DECLARES_METHOD → Placement.Placement.onEnterWorld (Runtime class dictionary)
- Placement.Placement — DECLARES_METHOD → Placement.Placement.onLeaveWorld (Runtime class dictionary)
- Placement.Placement — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Placement._AirDropCmpHandler — DECLARES_METHOD → Placement._AirDropCmpHandler._getAirdropCmp (Runtime class dictionary)
- Placement._AirDropCmpHandler — INHERITS → Placement.IPlacementHandler (Runtime class __bases__)
- Placement._AirdropBotHandler — DECLARES_METHOD → Placement._AirdropBotHandler.onCreated (Runtime class dictionary)
- Placement._AirdropBotHandler — INHERITS → Placement._AirDropCmpHandler (Runtime class __bases__)
- Placement._AirdropLootHandler — DECLARES_METHOD → Placement._AirdropLootHandler.onCreated (Runtime class dictionary)
- Placement._AirdropLootHandler — DECLARES_METHOD → Placement._AirdropLootHandler.onDestroyed (Runtime class dictionary)
- Placement._AirdropLootHandler — INHERITS → Placement._AirDropCmpHandler (Runtime class __bases__)
- Placement — IMPORTS → BigWorld (Runtime module namespace reference)
- Placement — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:19Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 54 relationships.
