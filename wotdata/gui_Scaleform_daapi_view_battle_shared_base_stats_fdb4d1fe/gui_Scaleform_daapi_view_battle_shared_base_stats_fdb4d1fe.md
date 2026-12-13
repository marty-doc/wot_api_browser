# gui.Scaleform.daapi.view.battle.shared.base_stats runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.base_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:15Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.base_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "IBattleSessionProvider", 
    "InviteToPlatoonLogger", 
    "StatsBase", 
    "StatsBaseMeta", 
    "absolute_import", 
    "dependency", 
    "events"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_serializeShortAdditionalInfo", 
    "_sessionProvider", 
    "logPlatoonInvite"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger._serializeShortAdditionalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger.logPlatoonInvite

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_StatsBase__handleHideCursor", 
    "_StatsBase__handleShowCursor", 
    "_dispose", 
    "_onToggleVisibility", 
    "_populate", 
    "acceptSquad", 
    "addToSquad", 
    "hasTabs", 
    "onToggleVisibility", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatsBaseMeta.StatsBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._onToggleVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.acceptSquad

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.addToSquad

- Kind: method
- Signature: (self, sessionID, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.hasTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.onToggleVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "acceptSquad", 
    "addToSquad", 
    "as_setIsInteractiveS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.acceptSquad

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.addToSquad

- Kind: method
- Signature: (self, sessionID, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta"
}

### gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.as_setIsInteractiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.base_stats.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger._serializeShortAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger.logPlatoonInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.InviteToPlatoonLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.acceptSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.addToSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta.as_setIsInteractiveS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBaseMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleHideCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._StatsBase__handleShowCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._onToggleVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.acceptSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.addToSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.onToggleVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase.hasTabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase — INHERITS → gui.Scaleform.daapi.view.meta.StatsBaseMeta.StatsBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.base_stats — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.base_stats — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:15Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 56 relationships.
