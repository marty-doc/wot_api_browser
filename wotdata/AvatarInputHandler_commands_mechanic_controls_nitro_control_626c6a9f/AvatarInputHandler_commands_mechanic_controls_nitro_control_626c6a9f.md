# AvatarInputHandler.commands.mechanic_controls.nitro_control runtime API

- Module: AvatarInputHandler.commands.mechanic_controls.nitro_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:36Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.mechanic_controls.nitro_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BigWorld", 
    "CLICK_THRESHOLD", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "NitroActivationControl", 
    "_logger", 
    "absolute_import", 
    "createNitroActivationControl", 
    "dependency", 
    "getPlayerVehicleMechanicComponent", 
    "logging", 
    "typing"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.CLICK_THRESHOLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider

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

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.InputHandlerCommand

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

### AvatarInputHandler.commands.mechanic_controls.nitro_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.InputHandlerCommand"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NitroActivationControl__alternateNitro", 
    "_NitroActivationControl__cancelNitro", 
    "_NitroActivationControl__sessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl._NitroActivationControl__alternateNitro

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl._NitroActivationControl__cancelNitro

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl"
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control._logger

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

### AvatarInputHandler.commands.mechanic_controls.nitro_control.createNitroActivationControl

- Kind: function
- Signature: (mechanic, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.commands.mechanic_controls.nitro_control.getPlayerVehicleMechanicComponent

- Kind: function
- Signature: (mechanicKey)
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

- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl._NitroActivationControl__alternateNitro (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl._NitroActivationControl__cancelNitro (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl — DECLARES_METHOD → AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.mechanic_controls.nitro_control.NitroActivationControl — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.mechanic_controls.nitro_control — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.commands.mechanic_controls.nitro_control — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.nitro_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.nitro_control — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.nitro_control — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.commands.mechanic_controls.nitro_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:36Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 48 relationships.
