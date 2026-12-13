# grinch.avatar_input_handler.commands.ability_binder runtime API

- Module: grinch.avatar_input_handler.commands.ability_binder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:26Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### grinch.avatar_input_handler.commands.ability_binder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "AbilityBinderCommand", 
    "BigWorld", 
    "CommandMapping", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "Keys", 
    "absolute_import", 
    "dependency"
  ]
}

### grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider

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

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider"
}

### grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand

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

### grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand.handleKeyEvent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.AbilityBinderCommand — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — DECLARES_PROPERTY → grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.avatar_input_handler.commands.ability_binder.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand — DECLARES_METHOD → grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- grinch.avatar_input_handler.commands.ability_binder.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- grinch.avatar_input_handler.commands.ability_binder — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.avatar_input_handler.commands.ability_binder — IMPORTS → CommandMapping (Runtime module namespace reference)
- grinch.avatar_input_handler.commands.ability_binder — IMPORTS → Keys (Runtime module namespace reference)
- grinch.avatar_input_handler.commands.ability_binder — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:51Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 44 relationships.
