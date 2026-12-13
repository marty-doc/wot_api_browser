# vehicle_systems.components.highlighter runtime API

- Module: vehicle_systems.components.highlighter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:24Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### vehicle_systems.components.highlighter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "EdgeHighlightComponent", 
    "EdgeHighlightComponentArgs", 
    "Highlighter", 
    "HighlighterSystem", 
    "IBattleSessionProvider", 
    "absolute_import", 
    "dependency", 
    "namedtuple", 
    "registerComponent", 
    "weakref"
  ]
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "colorIndex", 
    "drawMode", 
    "isFilled", 
    "playersTank"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.isFilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponent.playersTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponent"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

EdgeHighlightComponentArgs(colorIndex, drawMode, filled, isPlayer)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "colorIndex", 
    "drawMode", 
    "filled", 
    "isPlayer"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new EdgeHighlightComponentArgs object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new EdgeHighlightComponentArgs object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.colorIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.drawMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.filled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.EdgeHighlightComponentArgs"
}

### vehicle_systems.components.highlighter.Highlighter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "HIGHLIGHT_DISABLED", 
    "HIGHLIGHT_OFF", 
    "HIGHLIGHT_ON", 
    "HIGHLIGHT_SIMPLE", 
    "HIGHLIGHT_SUSPENDED", 
    "_Highlighter__doHighlightOperation", 
    "_Highlighter__getVehicle", 
    "_Highlighter__removeHighlightComponent", 
    "_Highlighter__updateHighlightComponent", 
    "activate", 
    "deactivate", 
    "destroy", 
    "domain", 
    "highlight", 
    "isDisabled", 
    "isOn", 
    "isSimpleEdge", 
    "removeHighlight", 
    "resumeHighlight", 
    "sessionProvider", 
    "setVehicle", 
    "setVehicleOwnership", 
    "status", 
    "suspendHighlight", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__doHighlightOperation

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__removeHighlightComponent

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter._Highlighter__updateHighlightComponent

- Kind: method
- Signature: (self, vehicle, status, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.activate

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.highlight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.isOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.isSimpleEdge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.removeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.resumeHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.setVehicleOwnership

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.Highlighter.suspendHighlight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.Highlighter"
}

### vehicle_systems.components.highlighter.HighlighterSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Activate", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.highlighter.HighlighterSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.HighlighterSystem"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider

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

### vehicle_systems.components.highlighter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.highlighter.IBattleSessionProvider"
}

### vehicle_systems.components.highlighter.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicle_systems.components.highlighter.registerComponent

- Kind: function
- Signature: (cls)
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

- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_METHOD → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._asdict (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_METHOD → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._make (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_METHOD → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs._replace (Runtime class dictionary)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.colorIndex (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.drawMode (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.filled (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponentArgs.isPlayer (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponentArgs — INHERITS → __builtin__.tuple (Runtime class __bases__)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.colorIndex (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.drawMode (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.isFilled (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — DECLARES_PROPERTY → vehicle_systems.components.highlighter.EdgeHighlightComponent.playersTank (Runtime property descriptor)
- vehicle_systems.components.highlighter.EdgeHighlightComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_systems.components.highlighter.HighlighterSystem — DECLARES_METHOD → vehicle_systems.components.highlighter.HighlighterSystem.update (Runtime class dictionary)
- vehicle_systems.components.highlighter.HighlighterSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__doHighlightOperation (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__getVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__removeHighlightComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter._Highlighter__updateHighlightComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.activate (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.deactivate (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.destroy (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.highlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.removeHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.resumeHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.setVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.setVehicleOwnership (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_METHOD → vehicle_systems.components.highlighter.Highlighter.suspendHighlight (Runtime class dictionary)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.isDisabled (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.isOn (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.isSimpleEdge (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — DECLARES_PROPERTY → vehicle_systems.components.highlighter.Highlighter.status (Runtime property descriptor)
- vehicle_systems.components.highlighter.Highlighter — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.exit (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.start (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.stop (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_METHOD → vehicle_systems.components.highlighter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.invitations (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — DECLARES_PROPERTY → vehicle_systems.components.highlighter.IBattleSessionProvider.shared (Runtime property descriptor)
- vehicle_systems.components.highlighter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.highlighter — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicle_systems.components.highlighter — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.highlighter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- vehicle_systems.components.highlighter — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:24Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 73 relationships.
