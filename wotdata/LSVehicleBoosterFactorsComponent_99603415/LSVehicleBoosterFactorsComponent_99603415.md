# LSVehicleBoosterFactorsComponent runtime API

- Module: LSVehicleBoosterFactorsComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:57Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### LSVehicleBoosterFactorsComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSVehicleBoosterFactorsComponent", 
    "absolute_import", 
    "applyBoosterFactors", 
    "dependency", 
    "getFactorsDiff"
  ]
}

### LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID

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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent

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

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.DynamicScriptComponent"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider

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

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.IBattleSessionProvider"
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onAvatarReady", 
    "applyFactors", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl", 
    "set_factors"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.applyFactors

- Kind: method
- Signature: (self, value, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

### LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.set_factors

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent"
}

### LSVehicleBoosterFactorsComponent.applyBoosterFactors

- Kind: function
- Signature: (value, factorName, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### LSVehicleBoosterFactorsComponent.getFactorsDiff

- Kind: function
- Signature: (factors1, factors2)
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

- LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent._onAvatarReady (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.applyFactors (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_METHOD → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.set_factors (Runtime class dictionary)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — DECLARES_PROPERTY → LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSVehicleBoosterFactorsComponent.LSVehicleBoosterFactorsComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSVehicleBoosterFactorsComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:57Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 53 relationships.
