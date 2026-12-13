# gui.battle_control.controllers.consumables.opt_device_in_battle runtime API

- Module: gui.battle_control.controllers.consumables.opt_device_in_battle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:14Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.consumables.opt_device_in_battle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BattleReplay", 
    "DevicesSound", 
    "IBattleSessionProvider", 
    "ImprovedConfiguration", 
    "OPT_DEVICE_USED", 
    "OptDeviceInBattle", 
    "R", 
    "ResurrectionOptDeviceInBattle", 
    "SoundGroups", 
    "StillStillOptDeviceInBattle", 
    "StillVehicleOptionalDevice", 
    "VEHICLE_DEVICE_INDICES", 
    "_getDescriptor", 
    "absolute_import", 
    "backport", 
    "createOptDeviceInBattle", 
    "dependency", 
    "functools", 
    "nations", 
    "skipOnRewind", 
    "text_styles", 
    "vehicles"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DevicesSound__camoNetEvents", 
    "_DevicesSound__enabled", 
    "_DevicesSound__eventsMap", 
    "_DevicesSound__resurrectionEventsMap", 
    "_DevicesSound__stereoEvents", 
    "arenaPeriodChange", 
    "playResurrectionSound", 
    "playSound", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.arenaPeriodChange

- Kind: method
- Signature: (cls, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playResurrectionSound

- Kind: method
- Signature: (cls, resurrectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playSound

- Kind: method
- Signature: (cls, deviceID, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.setEnabled

- Kind: method
- Signature: (cls, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider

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

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readConfig", 
    "ammoBayReduceFineFactor", 
    "engineReduceFineFactor", 
    "extraName"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OPT_DEVICE_USED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "apply", 
    "deviceID", 
    "getBattleStatus", 
    "getDescriptor", 
    "getIntCD", 
    "getStatus", 
    "isNeedGlow", 
    "isUsed", 
    "sessionProvider", 
    "updateStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.deviceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isNeedGlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.updateStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getModules", 
    "apply", 
    "getBattleStatus", 
    "getStatus", 
    "isNeedGlow", 
    "isResurrectionDeviceEnable", 
    "isUsed"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle._getModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.apply

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getBattleStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isNeedGlow

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isResurrectionDeviceEnable

- Kind: method
- Signature: (self, deviceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isUsed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "apply"
  ], 
  "bases": [
    "gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_checkAspect", 
    "_readConfig", 
    "activateWhenStillSec", 
    "transformFactors", 
    "updateFactorsDictWithTransformed", 
    "updateVehicleAttrFactorsForAspect"
  ], 
  "bases": [
    "items.artefacts.StaticOptionalDevice"
  ]
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._checkAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.transformFactors

- Kind: method
- Signature: (self, level, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateFactorsDictWithTransformed

- Kind: method
- Signature: (self, factorsDict, transformedFactors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice"
}

### gui.battle_control.controllers.consumables.opt_device_in_battle._getDescriptor

- Kind: function
- Signature: (deviceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.createOptDeviceInBattle

- Kind: function
- Signature: (deviceID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.consumables.opt_device_in_battle.skipOnRewind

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

- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.arenaPeriodChange (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playResurrectionSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.playSound (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound.setEnabled (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.DevicesSound — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration._readConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration.extraName (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ImprovedConfiguration — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getBattleStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getDescriptor (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getIntCD (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.getStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isNeedGlow (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.isUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.updateStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — DECLARES_PROPERTY → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle.deviceID (Runtime property descriptor)
- gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle._getModules (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getBattleStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.getStatus (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isNeedGlow (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isResurrectionDeviceEnable (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle.isUsed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.ResurrectionOptDeviceInBattle — INHERITS → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle.apply (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillStillOptDeviceInBattle — INHERITS → gui.battle_control.controllers.consumables.opt_device_in_battle.OptDeviceInBattle (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._checkAspect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice._readConfig (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.transformFactors (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateFactorsDictWithTransformed (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — DECLARES_METHOD → gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.battle_control.controllers.consumables.opt_device_in_battle.StillVehicleOptionalDevice — INHERITS → items.artefacts.StaticOptionalDevice (Runtime class __bases__)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → functools (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_control.controllers.consumables.opt_device_in_battle — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:05Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 78 relationships.
