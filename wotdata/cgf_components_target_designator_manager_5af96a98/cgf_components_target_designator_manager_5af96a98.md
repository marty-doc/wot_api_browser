# cgf_components.target_designator_manager runtime API

- Module: cgf_components.target_designator_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:15Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### cgf_components.target_designator_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DIRECT_DETECTION_TYPE", 
    "IBattleSessionProvider", 
    "IS_EDITOR", 
    "LocationMarkerSubType", 
    "SoundGroups", 
    "TargetDesignatorSoundSystem", 
    "VehiclePassengerInfoWatcher", 
    "absolute_import", 
    "dependency"
  ]
}

### cgf_components.target_designator_manager.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FORCED", 
    "ILLUMINATION_FLARE", 
    "RAYTRACE", 
    "RECON", 
    "SIGHT_POINTER_DETECTION", 
    "SIGHT_POINTER_IN_SECTOR", 
    "SPECIAL_RECON", 
    "SPECIAL_SIXTH_SENSE_TYPES", 
    "STEALTH_RADAR", 
    "UNSPOTTED"
  ], 
  "bases": []
}

### cgf_components.target_designator_manager.IBattleSessionProvider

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

### cgf_components.target_designator_manager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.IBattleSessionProvider"
}

### cgf_components.target_designator_manager.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.target_designator_manager.LocationMarkerSubType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "Reactions", 
    "_SOUND3D_SPOTTED_VEHICLE_HIT", 
    "_SOUND3D_UNSPOTTED_VEHICLE_HIT", 
    "_SOUND_SPOTTED_VEHICLE_HIT_PC", 
    "_SOUND_UNSPOTTED_VEHICLE_HIT_PC", 
    "_STATE_VEHICLE_HIT_PC_GROUP", 
    "_STATE_VEHICLE_HIT_PC_GROUP_OFF", 
    "_STATE_VEHICLE_HIT_PC_GROUP_ON", 
    "_TargetDesignatorSoundSystem__isEnemyVehicle", 
    "_TargetDesignatorSoundSystem__onSpottingIndicatorAction", 
    "_TargetDesignatorSoundSystem__onStaticMarkerAdded", 
    "_TargetDesignatorSoundSystem__onVehicleFeedbackReceived", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdate", 
    "_TargetDesignatorSoundSystem__onVehiclePassengerUpdating", 
    "_TargetDesignatorSoundSystem__play3DSound", 
    "_TargetDesignatorSoundSystem__playGlobalSound", 
    "_TargetDesignatorSoundSystem__sessionProvider", 
    "_TargetDesignatorSoundSystem__setGlobalState", 
    "onMappingLoaded", 
    "onMappingUnloaded"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction

- Kind: method
- Signature: (self, detectionType, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded

- Kind: method
- Signature: (self, _, __, position, locationMarkerSubtype, *___)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound

- Kind: method
- Signature: (cls, eventName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState

- Kind: method
- Signature: (cls, stateGroup, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.TargetDesignatorSoundSystem"
}

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

### cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.target_designator_manager.VehiclePassengerInfoWatcher"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.start (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_METHOD → cgf_components.target_designator_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.target_designator_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.target_designator_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.target_designator_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.target_designator_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.target_designator_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider — DECLARES_PROPERTY → cgf_components.target_designator_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- cgf_components.target_designator_manager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.target_designator_manager.LocationMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__isEnemyVehicle (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onSpottingIndicatorAction (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onStaticMarkerAdded (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehicleFeedbackReceived (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdate (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__onVehiclePassengerUpdating (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__play3DSound (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__playGlobalSound (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem._TargetDesignatorSoundSystem__setGlobalState (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingLoaded (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — DECLARES_METHOD → cgf_components.target_designator_manager.TargetDesignatorSoundSystem.onMappingUnloaded (Runtime class dictionary)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.target_designator_manager.TargetDesignatorSoundSystem — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher — DECLARES_METHOD → cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher — DECLARES_METHOD → cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher — DECLARES_METHOD → cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher — DECLARES_METHOD → cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher — DECLARES_METHOD → cgf_components.target_designator_manager.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- cgf_components.target_designator_manager.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- cgf_components.target_designator_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- cgf_components.target_designator_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.target_designator_manager — IMPORTS → SoundGroups (Runtime module namespace reference)
- cgf_components.target_designator_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:28Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 60 relationships.
