# LSBuffNotificationComponent runtime API

- Module: LSBuffNotificationComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:53Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### LSBuffNotificationComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DynamicScriptComponent", 
    "FloatParam", 
    "IBattleSessionProvider", 
    "LSBuffNotificationComponent", 
    "ListParam", 
    "ObjParam", 
    "StrParam", 
    "absolute_import", 
    "dependency", 
    "groupComponent"
  ]
}

### LSBuffNotificationComponent.BATTLE_CTRL_ID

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

### LSBuffNotificationComponent.DynamicScriptComponent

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

### LSBuffNotificationComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.DynamicScriptComponent"
}

### LSBuffNotificationComponent.FloatParam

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

### LSBuffNotificationComponent.IBattleSessionProvider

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

### LSBuffNotificationComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.IBattleSessionProvider"
}

### LSBuffNotificationComponent.LSBuffNotificationComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_onAvatarReady", 
    "_sessionProvider", 
    "buffKey", 
    "groupComponentConfig", 
    "groupComponentReader", 
    "lsBattleGuiCtrl", 
    "onDestroy", 
    "params", 
    "set_startTime"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSBuffNotificationComponent.LSBuffNotificationComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.LSBuffNotificationComponent"
}

### LSBuffNotificationComponent.LSBuffNotificationComponent.buffKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.LSBuffNotificationComponent"
}

### LSBuffNotificationComponent.LSBuffNotificationComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.LSBuffNotificationComponent"
}

### LSBuffNotificationComponent.LSBuffNotificationComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.LSBuffNotificationComponent"
}

### LSBuffNotificationComponent.LSBuffNotificationComponent.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSBuffNotificationComponent.LSBuffNotificationComponent"
}

### LSBuffNotificationComponent.LSBuffNotificationComponent.set_startTime

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.LSBuffNotificationComponent"
}

### LSBuffNotificationComponent.ListParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffNotificationComponent.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.ListParam"
}

### LSBuffNotificationComponent.ObjParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### LSBuffNotificationComponent.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSBuffNotificationComponent.ObjParam"
}

### LSBuffNotificationComponent.StrParam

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

### LSBuffNotificationComponent.groupComponent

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

- LSBuffNotificationComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSBuffNotificationComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNotificationComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNotificationComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNotificationComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_METHOD → LSBuffNotificationComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSBuffNotificationComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSBuffNotificationComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNotificationComponent.FloatParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_METHOD → LSBuffNotificationComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffNotificationComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffNotificationComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffNotificationComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffNotificationComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffNotificationComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSBuffNotificationComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSBuffNotificationComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSBuffNotificationComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSBuffNotificationComponent.LSBuffNotificationComponent — DECLARES_METHOD → LSBuffNotificationComponent.LSBuffNotificationComponent._onAvatarReady (Runtime class dictionary)
- LSBuffNotificationComponent.LSBuffNotificationComponent — DECLARES_METHOD → LSBuffNotificationComponent.LSBuffNotificationComponent.onDestroy (Runtime class dictionary)
- LSBuffNotificationComponent.LSBuffNotificationComponent — DECLARES_METHOD → LSBuffNotificationComponent.LSBuffNotificationComponent.set_startTime (Runtime class dictionary)
- LSBuffNotificationComponent.LSBuffNotificationComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.LSBuffNotificationComponent.buffKey (Runtime property descriptor)
- LSBuffNotificationComponent.LSBuffNotificationComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.LSBuffNotificationComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSBuffNotificationComponent.LSBuffNotificationComponent — DECLARES_PROPERTY → LSBuffNotificationComponent.LSBuffNotificationComponent.params (Runtime property descriptor)
- LSBuffNotificationComponent.LSBuffNotificationComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSBuffNotificationComponent.ListParam — DECLARES_METHOD → LSBuffNotificationComponent.ListParam._read (Runtime class dictionary)
- LSBuffNotificationComponent.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffNotificationComponent.ObjParam — DECLARES_METHOD → LSBuffNotificationComponent.ObjParam._read (Runtime class dictionary)
- LSBuffNotificationComponent.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffNotificationComponent.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- LSBuffNotificationComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:53Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 61 relationships.
