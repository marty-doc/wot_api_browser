# gui.veh_mechanics.battle.updaters.current_shell_damage_updater runtime API

- Module: gui.veh_mechanics.battle.updaters.current_shell_damage_updater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:54Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CurrentShellDamageUpdater", 
    "IBattleSessionProvider", 
    "ViewUpdater", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_CurrentShellDamageUpdater__getCurrentShellDamage", 
    "_CurrentShellDamageUpdater__onCurrentShellDamageChanged", 
    "_CurrentShellDamageUpdater__sessionProvider", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider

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

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.current_shell_damage_updater._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__getCurrentShellDamage (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater._CurrentShellDamageUpdater__onCurrentShellDamageChanged (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.CurrentShellDamageUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.start (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater.ViewUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater — IMPORTS → logging (Runtime module namespace reference)
- gui.veh_mechanics.battle.updaters.current_shell_damage_updater — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:54Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 49 relationships.
