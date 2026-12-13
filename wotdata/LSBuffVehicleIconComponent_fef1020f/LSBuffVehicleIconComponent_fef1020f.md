# LSBuffVehicleIconComponent runtime API

- Module: LSBuffVehicleIconComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:56Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### LSBuffVehicleIconComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "LSBuffVehicleIconComponent", 
    "StrParam", 
    "absolute_import", 
    "dependency", 
    "groupComponent"
  ]
}

### LSBuffVehicleIconComponent.BATTLE_CTRL_ID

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

### LSBuffVehicleIconComponent.DynamicScriptComponent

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

### LSBuffVehicleIconComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.DynamicScriptComponent"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider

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

### LSBuffVehicleIconComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.IBattleSessionProvider"
}

### LSBuffVehicleIconComponent.LSBuffVehicleIconComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_onAvatarReady", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "guiSessionProvider", 
    "icon", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffVehicleIconComponent.LSBuffVehicleIconComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.LSBuffVehicleIconComponent"
}

### LSBuffVehicleIconComponent.LSBuffVehicleIconComponent.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffVehicleIconComponent.LSBuffVehicleIconComponent"
}

### LSBuffVehicleIconComponent.LSBuffVehicleIconComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffVehicleIconComponent.LSBuffVehicleIconComponent"
}

### LSBuffVehicleIconComponent.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffVehicleIconComponent.groupComponent

- Kind: function
- Signature: (**specs)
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

- LSBuffVehicleIconComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSBuffVehicleIconComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffVehicleIconComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffVehicleIconComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffVehicleIconComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffVehicleIconComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffVehicleIconComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffVehicleIconComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffVehicleIconComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffVehicleIconComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffVehicleIconComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffVehicleIconComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffVehicleIconComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleIconComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleIconComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleIconComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleIconComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleIconComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSBuffVehicleIconComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffVehicleIconComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSBuffVehicleIconComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffVehicleIconComponent.LSBuffVehicleIconComponent — DECLARES_METHOD → LSBuffVehicleIconComponent.LSBuffVehicleIconComponent._onAvatarReady (Runtime class dictionary)
- LSBuffVehicleIconComponent.LSBuffVehicleIconComponent — DECLARES_METHOD → LSBuffVehicleIconComponent.LSBuffVehicleIconComponent.onDestroy (Runtime class dictionary)
- LSBuffVehicleIconComponent.LSBuffVehicleIconComponent — DECLARES_PROPERTY → LSBuffVehicleIconComponent.LSBuffVehicleIconComponent.icon (Runtime property descriptor)
- LSBuffVehicleIconComponent.LSBuffVehicleIconComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffVehicleIconComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffVehicleIconComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:56Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 53 relationships.
