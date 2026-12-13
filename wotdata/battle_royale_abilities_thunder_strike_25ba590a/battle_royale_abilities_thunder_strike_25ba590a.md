# battle_royale.abilities.thunder_strike runtime API

- Module: battle_royale.abilities.thunder_strike
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:35Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### battle_royale.abilities.thunder_strike

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "ComponentProperty", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "Math", 
    "ThunderStrike", 
    "ThunderStrikeLoader", 
    "ThunderStrikeSystem", 
    "ThunderStrikeVisualizer", 
    "absolute_import", 
    "dependency", 
    "registerComponent", 
    "vehicles"
  ]
}

### battle_royale.abilities.thunder_strike.CallbackDelayer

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

### battle_royale.abilities.thunder_strike.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

### battle_royale.abilities.thunder_strike.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

### battle_royale.abilities.thunder_strike.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

### battle_royale.abilities.thunder_strike.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

### battle_royale.abilities.thunder_strike.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

### battle_royale.abilities.thunder_strike.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.CallbackDelayer"
}

### battle_royale.abilities.thunder_strike.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.thunder_strike.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.thunder_strike.ComponentProperty"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider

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

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.IBattleSessionProvider"
}

### battle_royale.abilities.thunder_strike.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.thunder_strike.List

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

### battle_royale.abilities.thunder_strike.ThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "hitThunderStrike"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.abilities.thunder_strike.ThunderStrike.hitThunderStrike

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrike"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ThunderStrikeLoader__guiSessionProvider", 
    "_ThunderStrikeLoader__isAttackerAlly", 
    "_ThunderStrikeLoader__launch", 
    "_ThunderStrikeLoader__onPrefabLoaded", 
    "_ThunderStrikeLoader__onUpdateObservedVehicleData", 
    "_ThunderStrikeLoader__processHit", 
    "_ThunderStrikeLoader__removePrefab", 
    "_ThunderStrikeLoader__showGuiMarker", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__isAttackerAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__launch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onUpdateObservedVehicleData

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__processHit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__removePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__showGuiMarker

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeLoader.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeLoader"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Reactions", 
    "ThunderLoaderActivated", 
    "ThunderLoaderDeactivated", 
    "ThunderStrikeActivated", 
    "update", 
    "visualizeThunderStrike"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeSystem"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeSystem.visualizeThunderStrike

- Kind: method
- Signature: (self, _, __, go, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.thunder_strike.ThunderStrikeSystem"
}

### battle_royale.abilities.thunder_strike.ThunderStrikeVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "strikePrefab"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.thunder_strike.registerComponent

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

- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — DECLARES_METHOD → battle_royale.abilities.thunder_strike.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.thunder_strike.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.thunder_strike.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.thunder_strike.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__isAttackerAlly (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__launch (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onPrefabLoaded (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__processHit (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__removePrefab (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader._ThunderStrikeLoader__showGuiMarker (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader.activate (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeLoader — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeSystem.update (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrikeSystem.visualizeThunderStrike (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrikeSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrikeVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrike — DECLARES_METHOD → battle_royale.abilities.thunder_strike.ThunderStrike.hitThunderStrike (Runtime class dictionary)
- battle_royale.abilities.thunder_strike.ThunderStrike — INHERITS → BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.thunder_strike.ThunderStrike — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.abilities.thunder_strike — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → Math (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.thunder_strike — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:50Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 73 relationships.
