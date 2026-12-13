# SpawnKeyPointTeamInfo runtime API

- Module: SpawnKeyPointTeamInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:13Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### SpawnKeyPointTeamInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ArcadeControlMode", 
    "BigWorld", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "SpawnKeyPointTeamInfo", 
    "SpawnKeyPointTeamInfoBase", 
    "absolute_import", 
    "dependency", 
    "nextTick"
  ]
}

### SpawnKeyPointTeamInfo.ArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.postmortemCamParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.ArcadeControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.ArcadeControlMode"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent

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

### SpawnKeyPointTeamInfo.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.DynamicScriptComponent"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider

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

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.IBattleSessionProvider"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow", 
    "_SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints", 
    "_avatar", 
    "_onAvatarReady", 
    "guiSessionProvider", 
    "onDestroy", 
    "set_spawnKeyPointsCloseTime"
  ], 
  "bases": [
    "battle_royale_client_common.SpawnKeyPointTeamInfoBase.SpawnKeyPointTeamInfoBase", 
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.set_spawnKeyPointsCloseTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_avatar", 
    "_doLog", 
    "isVehiclePlaced", 
    "onDestroy", 
    "placed", 
    "set_availableSpawnKeyPoints", 
    "set_spawnKeyPointsCloseTime", 
    "set_teamSpawnKeyPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._avatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._doLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.isVehiclePlaced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.placed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_availableSpawnKeyPoints

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_spawnKeyPointsCloseTime

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_teamSpawnKeyPoints

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase"
}

### SpawnKeyPointTeamInfo.nextTick

- Kind: function
- Signature: (func)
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

- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode._setupCamera (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.create (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.destroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.enable (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_METHOD → SpawnKeyPointTeamInfo.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- SpawnKeyPointTeamInfo.ArcadeControlMode — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- SpawnKeyPointTeamInfo.ArcadeControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_METHOD → SpawnKeyPointTeamInfo.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent._isValid (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent.keyName (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.DynamicScriptComponent.spaceID (Runtime property descriptor)
- SpawnKeyPointTeamInfo.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.exit (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.getCtx (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.start (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.stop (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_METHOD → SpawnKeyPointTeamInfo.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.battleCache (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.dynamic (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.invitations (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.IBattleSessionProvider.shared (Runtime property descriptor)
- SpawnKeyPointTeamInfo.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._avatar (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase._doLog (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.isVehiclePlaced (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_availableSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_spawnKeyPointsCloseTime (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.set_teamSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — DECLARES_PROPERTY → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase.placed (Runtime property descriptor)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfoBase — INHERITS → __builtin__.object (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onCloseChooseSpawnKeyPointsWindow (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._SpawnKeyPointTeamInfo__onReceiveTeamSpawnKeyPoints (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._avatar (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo._onAvatarReady (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.onDestroy (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — DECLARES_METHOD → SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo.set_spawnKeyPointsCloseTime (Runtime class dictionary)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — INHERITS → battle_royale_client_common.SpawnKeyPointTeamInfoBase.SpawnKeyPointTeamInfoBase (Runtime class __bases__)
- SpawnKeyPointTeamInfo.SpawnKeyPointTeamInfo — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- SpawnKeyPointTeamInfo — IMPORTS → BigWorld (Runtime module namespace reference)
- SpawnKeyPointTeamInfo — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:13Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 79 relationships.
