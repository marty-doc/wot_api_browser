# LSVehicleDissolveComponent runtime API

- Module: LSVehicleDissolveComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:58Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### LSVehicleDissolveComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "CallbackDelayer", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleDissolveComponent", 
    "VehiclePartsTuple", 
    "_DISSOLVE_FACTOR_STEP", 
    "_DISSOLVE_FULL_FACTOR", 
    "_DISSOLVE_INSTANT_FACTOR", 
    "_DISSOLVE_TIME_TICK", 
    "_INSTANT_DISSOLVE_TIME_PASSED", 
    "absolute_import", 
    "dependency"
  ]
}

### LSVehicleDissolveComponent.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### LSVehicleDissolveComponent.CallbackDelayer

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

### LSVehicleDissolveComponent.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

### LSVehicleDissolveComponent.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

### LSVehicleDissolveComponent.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

### LSVehicleDissolveComponent.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

### LSVehicleDissolveComponent.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

### LSVehicleDissolveComponent.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.CallbackDelayer"
}

### LSVehicleDissolveComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LSVehicleDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.DynamicScriptComponent"
}

### LSVehicleDissolveComponent.IBattleSessionProvider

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

### LSVehicleDissolveComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.IBattleSessionProvider"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSVehicleDissolveComponent__dissolve", 
    "_LSVehicleDissolveComponent__hideModel", 
    "_LSVehicleDissolveComponent__onAppearanceReady", 
    "_LSVehicleDissolveComponent__onModelChanged", 
    "_onAvatarReady", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__dissolve

- Kind: method
- Signature: (self, factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__hideModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onModelChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.LSVehicleDissolveComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.LSVehicleDissolveComponent"
}

### LSVehicleDissolveComponent.VehiclePartsTuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehiclePartsTuple(chassis, hull, turret, gun)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "chassis", 
    "gun", 
    "hull", 
    "turret"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### LSVehicleDissolveComponent.VehiclePartsTuple._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent.VehiclePartsTuple._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehiclePartsTuple object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent.VehiclePartsTuple._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehiclePartsTuple object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent.VehiclePartsTuple.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent.VehiclePartsTuple.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent.VehiclePartsTuple.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent.VehiclePartsTuple.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleDissolveComponent.VehiclePartsTuple"
}

### LSVehicleDissolveComponent._DISSOLVE_FACTOR_STEP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### LSVehicleDissolveComponent._DISSOLVE_FULL_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### LSVehicleDissolveComponent._DISSOLVE_INSTANT_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### LSVehicleDissolveComponent._DISSOLVE_TIME_TICK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### LSVehicleDissolveComponent._INSTANT_DISSOLVE_TIME_PASSED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSVehicleDissolveComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleDissolveComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleDissolveComponent.CallbackDelayer — DECLARES_METHOD → LSVehicleDissolveComponent.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer — DECLARES_METHOD → LSVehicleDissolveComponent.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer — DECLARES_METHOD → LSVehicleDissolveComponent.CallbackDelayer.delayCallback (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer — DECLARES_METHOD → LSVehicleDissolveComponent.CallbackDelayer.destroy (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer — DECLARES_METHOD → LSVehicleDissolveComponent.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer — DECLARES_METHOD → LSVehicleDissolveComponent.CallbackDelayer.stopCallback (Runtime class dictionary)
- LSVehicleDissolveComponent.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDissolveComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDissolveComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDissolveComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleDissolveComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDissolveComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDissolveComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDissolveComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleDissolveComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleDissolveComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleDissolveComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleDissolveComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleDissolveComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleDissolveComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleDissolveComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleDissolveComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleDissolveComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleDissolveComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_METHOD → LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__dissolve (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_METHOD → LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__hideModel (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_METHOD → LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onAppearanceReady (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_METHOD → LSVehicleDissolveComponent.LSVehicleDissolveComponent._LSVehicleDissolveComponent__onModelChanged (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_METHOD → LSVehicleDissolveComponent.LSVehicleDissolveComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_METHOD → LSVehicleDissolveComponent.LSVehicleDissolveComponent.onDestroy (Runtime class dictionary)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — DECLARES_PROPERTY → LSVehicleDissolveComponent.LSVehicleDissolveComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSVehicleDissolveComponent.LSVehicleDissolveComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_METHOD → LSVehicleDissolveComponent.VehiclePartsTuple._asdict (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_METHOD → LSVehicleDissolveComponent.VehiclePartsTuple._make (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_METHOD → LSVehicleDissolveComponent.VehiclePartsTuple._replace (Runtime class dictionary)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_PROPERTY → LSVehicleDissolveComponent.VehiclePartsTuple.chassis (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_PROPERTY → LSVehicleDissolveComponent.VehiclePartsTuple.gun (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_PROPERTY → LSVehicleDissolveComponent.VehiclePartsTuple.hull (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple — DECLARES_PROPERTY → LSVehicleDissolveComponent.VehiclePartsTuple.turret (Runtime property descriptor)
- LSVehicleDissolveComponent.VehiclePartsTuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- LSVehicleDissolveComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSVehicleDissolveComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:58Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 72 relationships.
