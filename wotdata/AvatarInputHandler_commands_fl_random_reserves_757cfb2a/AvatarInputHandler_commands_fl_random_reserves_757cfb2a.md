# AvatarInputHandler.commands.fl_random_reserves runtime API

- Module: AvatarInputHandler.commands.fl_random_reserves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:18Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.fl_random_reserves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CommandMapping", 
    "FLRandomReserves", 
    "IBattleSessionProvider", 
    "InputHandlerCommand", 
    "absolute_import", 
    "dependency", 
    "randomReservesEvents"
  ]
}

### AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FLRandomReserves__FIRST_RESERVE_INDEX", 
    "_FLRandomReserves__SECOND_RESERVE_INDEX", 
    "_FLRandomReserves__guiSessionProvider", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider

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

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider"
}

### AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand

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

### AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand"
}

### AvatarInputHandler.commands.fl_random_reserves.randomReservesEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "onUpdate", 
      "type": "Event.Event"
    }, 
    {
      "name": "onSelectedReserve", 
      "type": "Event.Event"
    }, 
    {
      "name": "onChangedReservesModifier", 
      "type": "Event.Event"
    }, 
    {
      "name": "hidePanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShownPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "onShowPanel", 
      "type": "Event.Event"
    }, 
    {
      "name": "showPanel", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReservesEvents.ReservesEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.FLRandomReserves — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.commands.fl_random_reserves.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.fl_random_reserves.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.fl_random_reserves — EXPOSES_RUNTIME_INSTANCE → ReservesEvents.ReservesEvents (Instance found in module global namespace)
- AvatarInputHandler.commands.fl_random_reserves — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.fl_random_reserves — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:35Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 43 relationships.
