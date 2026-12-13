# AvatarInputHandler.commands.vehicle_upgrade_control runtime API

- Module: AvatarInputHandler.commands.vehicle_upgrade_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:19Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.vehicle_upgrade_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CommandMapping", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "VehicleUpdateControl", 
    "VehicleUpgradePanelControl", 
    "absolute_import", 
    "dependency", 
    "event_dispatcher"
  ]
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider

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

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.InputHandlerCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### AvatarInputHandler.commands.vehicle_upgrade_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.InputHandlerCommand"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpdateControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleUpdateControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpdateControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpdateControl"
}

### AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpgradePanelControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleUpgradePanelControl__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpgradePanelControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpgradePanelControl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.vehicle_upgrade_control.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.vehicle_upgrade_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpdateControl — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpdateControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpdateControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpgradePanelControl — DECLARES_METHOD → AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpgradePanelControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.vehicle_upgrade_control.VehicleUpgradePanelControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.vehicle_upgrade_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.vehicle_upgrade_control — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.commands.vehicle_upgrade_control — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:36Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 45 relationships.
