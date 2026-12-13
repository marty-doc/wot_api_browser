# visual_script_client.player_blocks runtime API

- Module: visual_script_client.player_blocks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:02Z
- Symbols: 213
- Resources: 0

## Runtime symbols

### visual_script_client.player_blocks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "ASPECT", 
    "Avatar", 
    "BigWorld", 
    "Block", 
    "CTRL_MODES", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "EDITOR_TYPE", 
    "EQUIPMENT_STAGES", 
    "GetPlayerEquipmentState", 
    "GetPlayerEquipments", 
    "GetPlayerGunDispersionAngles", 
    "GetPlayerGunMarkerInfo", 
    "GetPlayerShellsState", 
    "GetPlayerVehicleDeviceState", 
    "GetPlayerVehicleGun", 
    "GetPlayerVehicleTankmanState", 
    "InitParam", 
    "IsControlModeActive", 
    "Meta", 
    "OnGunMarkerPenetrationStateChanged", 
    "OnPlayerAutoAim", 
    "OnPlayerControlModeChange", 
    "OnPlayerMoveVehicle", 
    "OnPlayerSPGMode", 
    "OnPlayerShotHit", 
    "OnPlayerShotMissed", 
    "OnPlayerSnipeMode", 
    "OnPlayerUsedAOEEquipment", 
    "OnPlayerVehicleAreaTrigger", 
    "OnPlayerVehicleContinuousBurstStart", 
    "OnPlayerVehicleContinuousBurstStop", 
    "OnPlayerVehicleDetectEnemy", 
    "OnPlayerVehicleDeviceCrit", 
    "OnPlayerVehicleDiscreteShoot", 
    "OnPlayerVehicleFireEvent", 
    "OnPlayerVehicleStun", 
    "OnPlayerVehicleTankmanEvent", 
    "OnShowTracer", 
    "OnVehicleSixthSenseActivated", 
    "PlayerControlMode", 
    "PlayerEventMeta", 
    "PlayerMeta", 
    "SLOT_TYPE", 
    "Stage", 
    "TriggerListener", 
    "TriggersManager", 
    "TunableEventBlock", 
    "TunablePlayerVehicleEventBlock", 
    "VScriptEnum", 
    "absolute_import", 
    "arrayOf", 
    "buildStrKeysValue", 
    "dependencyImporter", 
    "equipment_ctrl", 
    "errorVScript", 
    "getPartName", 
    "getPartNames", 
    "getPartState", 
    "gun_marker_ctrl", 
    "helpers", 
    "isMainGunInstallation", 
    "typing", 
    "vehicles", 
    "weakref"
  ]
}

### visual_script_client.player_blocks.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.Block

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.player_blocks.Block._getInitParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block._getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block._makeDataInputSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block._makeDataOutputSlot

- Kind: method
- Signature: (self, name, slotType, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block._makeEventInputSlot

- Kind: method
- Signature: (self, name, fun)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block._makeEventOutputSlot

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block._writeLog

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.blockId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.isOnStartScriptCallRequired

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.planName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.Block.validateAllRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Block"
}

### visual_script_client.player_blocks.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### visual_script_client.player_blocks.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "COOLDOWN", 
    "DEPLOYING", 
    "EXHAUSTED", 
    "INTERRUPTED", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "SHARED_COOLDOWN", 
    "STARTUP_COOLDOWN", 
    "UNAVAILABLE", 
    "WAIT_FOR_CHOICE", 
    "toString"
  ], 
  "bases": []
}

### visual_script_client.player_blocks.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.EQUIPMENT_STAGES"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_canBeActivated", 
    "_equipment", 
    "_getIsReady", 
    "_getPrevStage", 
    "_getStage", 
    "_getTotalTime", 
    "_isAvailableToUse", 
    "_isEquipped"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._canBeActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._equipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getPrevStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._getTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._isAvailableToUse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipmentState._isEquipped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipmentState"
}

### visual_script_client.player_blocks.GetPlayerEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getEquipments"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerEquipments._getEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerEquipments"
}

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getCurrentDispersions", 
    "_getIdealDispersion"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getCurrentDispersions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunDispersionAngles"
}

### visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getIdealDispersion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunDispersionAngles"
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDirection", 
    "_getPosition", 
    "_getSize", 
    "_markerInfo"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

### visual_script_client.player_blocks.GetPlayerGunMarkerInfo._markerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.GetPlayerGunMarkerInfo"
}

### visual_script_client.player_blocks.GetPlayerShellsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_curLoadPercentLeft", 
    "_shells"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerShellsState._curLoadPercentLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerShellsState"
}

### visual_script_client.player_blocks.GetPlayerShellsState._shells

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerShellsState"
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_execHasDevice", 
    "_execState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execHasDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState"
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState"
}

### visual_script_client.player_blocks.GetPlayerVehicleDeviceState.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleDeviceState"
}

### visual_script_client.player_blocks.GetPlayerVehicleGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGunDirection", 
    "_getGunPosition"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerVehicleGun._getGunDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleGun"
}

### visual_script_client.player_blocks.GetPlayerVehicleGun._getGunPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleGun"
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_execHasTankman", 
    "_execState", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execHasTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState"
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState"
}

### visual_script_client.player_blocks.GetPlayerVehicleTankmanState.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.GetPlayerVehicleTankmanState"
}

### visual_script_client.player_blocks.InitParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.IsControlModeActive

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_IsControlModeActive__execute", 
    "blockAspects"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.IsControlModeActive._IsControlModeActive__execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.IsControlModeActive"
}

### visual_script_client.player_blocks.IsControlModeActive.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.IsControlModeActive"
}

### visual_script_client.player_blocks.Meta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon", 
    "blockModule", 
    "blockName", 
    "initParams", 
    "mode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.Meta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.blockModule

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.blockName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.Meta.mode

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Meta"
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_onGunMarkerStateChanged", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._onGunMarkerStateChanged

- Kind: method
- Signature: (self, _, gunMarkerState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

### visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged"
}

### visual_script_client.player_blocks.OnPlayerAutoAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnter", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerAutoAim._callOnEnter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

### visual_script_client.player_blocks.OnPlayerAutoAim._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

### visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerAutoAim"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_OnPlayerControlModeChange__CTRL_MODE_ANY", 
    "_OnPlayerControlModeChange__setOutputValues", 
    "_callOnEnter", 
    "_callOnExit", 
    "captionText", 
    "initParams", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerControlModeChange._OnPlayerControlModeChange__setOutputValues

- Kind: method
- Signature: (self, previousMode, currentMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange._callOnEnter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.captionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.initParams

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerControlModeChange.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerControlModeChange"
}

### visual_script_client.player_blocks.OnPlayerMoveVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_processMoveCommand", 
    "onPlayerMove"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerMoveVehicle._processMoveCommand

- Kind: method
- Signature: (moveCommands, commandToCheck, slotToSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerMoveVehicle"
}

### visual_script_client.player_blocks.OnPlayerMoveVehicle.onPlayerMove

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerMoveVehicle"
}

### visual_script_client.player_blocks.OnPlayerSPGMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnterTopDown", 
    "_callOnEnterTrajectory", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTopDown

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTrajectory

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

### visual_script_client.player_blocks.OnPlayerSPGMode._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

### visual_script_client.player_blocks.OnPlayerSPGMode.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

### visual_script_client.player_blocks.OnPlayerSPGMode.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

### visual_script_client.player_blocks.OnPlayerSPGMode.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSPGMode"
}

### visual_script_client.player_blocks.OnPlayerShotHit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerShotHit"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerShotHit._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotHit"
}

### visual_script_client.player_blocks.OnPlayerShotHit.onPlayerShotHit

- Kind: method
- Signature: (self, target, flags, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotHit"
}

### visual_script_client.player_blocks.OnPlayerShotMissed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerShotMissed"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerShotMissed._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotMissed"
}

### visual_script_client.player_blocks.OnPlayerShotMissed.onPlayerShotMissed

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerShotMissed"
}

### visual_script_client.player_blocks.OnPlayerSnipeMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOnEnter", 
    "_callOnExit", 
    "onFinishScript", 
    "onStartScript", 
    "onTriggerActivated", 
    "onTriggerDeactivated"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.OnPlayerSnipeMode._callOnEnter

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

### visual_script_client.player_blocks.OnPlayerSnipeMode._callOnExit

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

### visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerSnipeMode"
}

### visual_script_client.player_blocks.OnPlayerUsedAOEEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onPlayerUsedAoEEquipment"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerUsedAOEEquipment.onPlayerUsedAoEEquipment

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerUsedAOEEquipment"
}

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerEnterTrigger", 
    "validate"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger"
}

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.onPlayerEnterTrigger

- Kind: method
- Signature: (self, trigger, enter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger"
}

### visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger"
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerContinuousBurstStart"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart"
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart.onPlayerContinuousBurstStart

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart"
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerContinuousBurstStop"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop"
}

### visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop.onPlayerContinuousBurstStop

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop"
}

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerDetectEnemy"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy"
}

### visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy.onPlayerDetectEnemy

- Kind: method
- Signature: (self, new, lost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy"
}

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleDeviceEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit"
}

### visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit.onPlayerVehicleDeviceEvent

- Kind: method
- Signature: (self, deviceName, isCritical, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit"
}

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerDiscreteShoot"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot"
}

### visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot.onPlayerDiscreteShoot

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot"
}

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleFireEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleFireEvent"
}

### visual_script_client.player_blocks.OnPlayerVehicleFireEvent.onPlayerVehicleFireEvent

- Kind: method
- Signature: (self, isStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleFireEvent"
}

### visual_script_client.player_blocks.OnPlayerVehicleStun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "_reset", 
    "onStunInfoUpdated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleStun._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun"
}

### visual_script_client.player_blocks.OnPlayerVehicleStun._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun"
}

### visual_script_client.player_blocks.OnPlayerVehicleStun.onStunInfoUpdated

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleStun"
}

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onPlayerVehicleTankmanEvent"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent"
}

### visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent.onPlayerVehicleTankmanEvent

- Kind: method
- Signature: (self, tankmanName, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent"
}

### visual_script_client.player_blocks.OnShowTracer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_callOutput", 
    "onShowTracer"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnShowTracer._callOutput

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnShowTracer"
}

### visual_script_client.player_blocks.OnShowTracer.onShowTracer

- Kind: method
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnShowTracer"
}

### visual_script_client.player_blocks.OnVehicleSixthSenseActivated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "onSixthSenceActivated"
  ], 
  "bases": [
    "visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock", 
    "visual_script_client.player_blocks.PlayerEventMeta"
  ]
}

### visual_script_client.player_blocks.OnVehicleSixthSenseActivated.onSixthSenceActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.OnVehicleSixthSenseActivated"
}

### visual_script_client.player_blocks.PlayerControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "nameToIndex", 
    "slotType", 
    "vs_aspects", 
    "vs_enum"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.player_blocks.PlayerControlMode._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

### visual_script_client.player_blocks.PlayerControlMode.nameToIndex

- Kind: method
- Signature: (cls, ctrlModeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

### visual_script_client.player_blocks.PlayerControlMode.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

### visual_script_client.player_blocks.PlayerControlMode.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

### visual_script_client.player_blocks.PlayerControlMode.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerControlMode"
}

### visual_script_client.player_blocks.PlayerEventMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.player_blocks.PlayerMeta"
  ]
}

### visual_script_client.player_blocks.PlayerEventMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerEventMeta"
}

### visual_script_client.player_blocks.PlayerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_avatar", 
    "blockAspects", 
    "blockCategory", 
    "blockColor", 
    "blockIcon"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

### visual_script_client.player_blocks.PlayerMeta._avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

### visual_script_client.player_blocks.PlayerMeta.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

### visual_script_client.player_blocks.PlayerMeta.blockCategory

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

### visual_script_client.player_blocks.PlayerMeta.blockColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

### visual_script_client.player_blocks.PlayerMeta.blockIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.PlayerMeta"
}

### visual_script_client.player_blocks.SLOT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.Stage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "visual_script.type.VScriptEnum"
  ]
}

### visual_script_client.player_blocks.Stage.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Stage"
}

### visual_script_client.player_blocks.Stage.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.Stage"
}

### visual_script_client.player_blocks.TriggerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "destroy", 
    "onAutoAim", 
    "onPlayerContinuousBurstStart", 
    "onPlayerContinuousBurstStop", 
    "onPlayerDetectEnemy", 
    "onPlayerDetected", 
    "onPlayerDiscreteShoot", 
    "onPlayerEnterTrigger", 
    "onPlayerMove", 
    "onPlayerShotHit", 
    "onPlayerShotMissed", 
    "onPlayerUsedAoEEquipment", 
    "onPlayerVehicleDeviceEvent", 
    "onPlayerVehicleFireEvent", 
    "onPlayerVehicleTankmanEvent", 
    "onShowTracer", 
    "onSixthSenceActivated", 
    "onStunInfoUpdated", 
    "onTriggerActivated", 
    "onTriggerDeactivated", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "TriggersManager.ITriggerListener"
  ]
}

### visual_script_client.player_blocks.TriggerListener.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onAutoAim

- Kind: method
- Signature: (self, isOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStart

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStop

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerDetectEnemy

- Kind: method
- Signature: (self, new, lost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerDetected

- Kind: method
- Signature: (self, isDetected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerDiscreteShoot

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerEnterTrigger

- Kind: method
- Signature: (self, trigger, enter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerMove

- Kind: method
- Signature: (self, moveCommands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerShotHit

- Kind: method
- Signature: (self, target, flags, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerShotMissed

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerUsedAoEEquipment

- Kind: method
- Signature: (self, name, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleDeviceEvent

- Kind: method
- Signature: (self, deviceName, isCritical, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleFireEvent

- Kind: method
- Signature: (self, isStart)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onPlayerVehicleTankmanEvent

- Kind: method
- Signature: (self, tankmanName, isHit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onShowTracer

- Kind: method
- Signature: (self, attacker, isRicochet, startPoint, velocity, gravity, maxShotDist, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onSixthSenceActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onStunInfoUpdated

- Kind: method
- Signature: (self, stunInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onTriggerActivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.onTriggerDeactivated

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TriggerListener.unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TriggerListener"
}

### visual_script_client.player_blocks.TunableEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_EVENT_SLOT_NAMES", 
    "_isReady", 
    "_push", 
    "eventProcessor", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block"
  ]
}

### visual_script_client.player_blocks.TunableEventBlock._isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

### visual_script_client.player_blocks.TunableEventBlock._push

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

### visual_script_client.player_blocks.TunableEventBlock.eventProcessor

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

### visual_script_client.player_blocks.TunableEventBlock.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunableEventBlock"
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "blockAspects", 
    "onFinishScript", 
    "onStartScript"
  ], 
  "bases": [
    "visual_script.tunable_event_block.TunableEventBlock", 
    "visual_script_client.vehicle_common.TriggerListener"
  ]
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.blockAspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock"
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onFinishScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock"
}

### visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onStartScript

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.TunablePlayerVehicleEventBlock"
}

### visual_script_client.player_blocks.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script_client.player_blocks.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

### visual_script_client.player_blocks.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

### visual_script_client.player_blocks.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

### visual_script_client.player_blocks.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

### visual_script_client.player_blocks.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script_client.player_blocks.VScriptEnum"
}

### visual_script_client.player_blocks.arrayOf

- Kind: function
- Signature: (slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.buildStrKeysValue

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.errorVScript

- Kind: function
- Signature: (owner, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.getPartName

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.getPartNames

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.getPartState

- Kind: function
- Signature: (originalPartName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script_client.player_blocks.isMainGunInstallation

- Kind: function
- Signature: (gunInstallationIndex)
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

- visual_script_client.player_blocks.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._getInitParams (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._getSlots (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block._writeLog (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.blockId (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.captionText (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.planName (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.validate (Runtime class dictionary)
- visual_script_client.player_blocks.Block — DECLARES_METHOD → visual_script_client.player_blocks.Block.validateAllRequired (Runtime class dictionary)
- visual_script_client.player_blocks.Block — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.player_blocks.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.EQUIPMENT_STAGES — DECLARES_METHOD → visual_script_client.player_blocks.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._canBeActivated (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getIsReady (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getPrevStage (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getStage (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._getTotalTime (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._isAvailableToUse (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipmentState._isEquipped (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipmentState — DECLARES_PROPERTY → visual_script_client.player_blocks.GetPlayerEquipmentState._equipment (Runtime property descriptor)
- visual_script_client.player_blocks.GetPlayerEquipmentState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipmentState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipments — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerEquipments._getEquipments (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerEquipments — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerEquipments — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getCurrentDispersions (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunDispersionAngles._getIdealDispersion (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunDispersionAngles — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getDirection (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getPosition (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._getSize (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — DECLARES_PROPERTY → visual_script_client.player_blocks.GetPlayerGunMarkerInfo._markerInfo (Runtime property descriptor)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerGunMarkerInfo — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerShellsState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerShellsState._curLoadPercentLeft (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerShellsState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerShellsState._shells (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerShellsState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerShellsState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execHasDevice (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleDeviceState._execState (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleDeviceState.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleDeviceState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleGun — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleGun._getGunDirection (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleGun — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleGun._getGunPosition (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleGun — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleGun — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execHasTankman (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleTankmanState._execState (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — DECLARES_METHOD → visual_script_client.player_blocks.GetPlayerVehicleTankmanState.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.GetPlayerVehicleTankmanState — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.InitParam — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive — DECLARES_METHOD → visual_script_client.player_blocks.IsControlModeActive._IsControlModeActive__execute (Runtime class dictionary)
- visual_script_client.player_blocks.IsControlModeActive — DECLARES_METHOD → visual_script_client.player_blocks.IsControlModeActive.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.IsControlModeActive — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.IsControlModeActive — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockCategory (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockColor (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockModule (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.blockName (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.initParams (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — DECLARES_METHOD → visual_script_client.player_blocks.Meta.mode (Runtime class dictionary)
- visual_script_client.player_blocks.Meta — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged._onGunMarkerStateChanged (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — DECLARES_METHOD → visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnGunMarkerPenetrationStateChanged — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerAutoAim.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerAutoAim — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerAutoAim — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange._OnPlayerControlModeChange__setOutputValues (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.captionText (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.initParams (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerControlModeChange.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerControlModeChange — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerControlModeChange — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerMoveVehicle._processMoveCommand (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerMoveVehicle.onPlayerMove (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerMoveVehicle — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTopDown (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode._callOnEnterTrajectory (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSPGMode.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSPGMode — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSPGMode — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotHit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotHit._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotHit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotHit.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotHit — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotHit — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotMissed — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotMissed._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotMissed — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerShotMissed.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerShotMissed — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerShotMissed — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode._callOnEnter (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode._callOnExit (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerSnipeMode.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerSnipeMode — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerSnipeMode — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerUsedAOEEquipment.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerUsedAOEEquipment — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger.validate (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleAreaTrigger — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStart — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleContinuousBurstStop — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDetectEnemy — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDeviceCrit — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleDiscreteShoot — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleFireEvent._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleFireEvent.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleFireEvent — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleStun — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleStun._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleStun._reset (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleStun.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleStun — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleStun — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — DECLARES_METHOD → visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnPlayerVehicleTankmanEvent — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnShowTracer — DECLARES_METHOD → visual_script_client.player_blocks.OnShowTracer._callOutput (Runtime class dictionary)
- visual_script_client.player_blocks.OnShowTracer — DECLARES_METHOD → visual_script_client.player_blocks.OnShowTracer.onShowTracer (Runtime class dictionary)
- visual_script_client.player_blocks.OnShowTracer — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnShowTracer — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated — DECLARES_METHOD → visual_script_client.player_blocks.OnVehicleSixthSenseActivated.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated — INHERITS → visual_script_client.player_blocks.PlayerEventMeta (Runtime class __bases__)
- visual_script_client.player_blocks.OnVehicleSixthSenseActivated — INHERITS → visual_script_client.vehicle_common.TunablePlayerVehicleEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.nameToIndex (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.slotType (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.vs_aspects (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — DECLARES_METHOD → visual_script_client.player_blocks.PlayerControlMode.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerControlMode — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerEventMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerEventMeta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerEventMeta — INHERITS → visual_script_client.player_blocks.PlayerMeta (Runtime class __bases__)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockCategory (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockColor (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_METHOD → visual_script_client.player_blocks.PlayerMeta.blockIcon (Runtime class dictionary)
- visual_script_client.player_blocks.PlayerMeta — DECLARES_PROPERTY → visual_script_client.player_blocks.PlayerMeta._avatar (Runtime property descriptor)
- visual_script_client.player_blocks.PlayerMeta — INHERITS → visual_script.block.Meta (Runtime class __bases__)
- visual_script_client.player_blocks.SLOT_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks.Stage — DECLARES_METHOD → visual_script_client.player_blocks.Stage.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.Stage — DECLARES_METHOD → visual_script_client.player_blocks.Stage.vs_name (Runtime class dictionary)
- visual_script_client.player_blocks.Stage — INHERITS → visual_script.type.VScriptEnum (Runtime class __bases__)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.destroy (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onAutoAim (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStart (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerContinuousBurstStop (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerDetectEnemy (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerDetected (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerDiscreteShoot (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerEnterTrigger (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerMove (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerShotHit (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerShotMissed (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerUsedAoEEquipment (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerVehicleDeviceEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerVehicleFireEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onPlayerVehicleTankmanEvent (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onShowTracer (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onSixthSenceActivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onStunInfoUpdated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onTriggerActivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.onTriggerDeactivated (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.subscribe (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — DECLARES_METHOD → visual_script_client.player_blocks.TriggerListener.unsubscribe (Runtime class dictionary)
- visual_script_client.player_blocks.TriggerListener — INHERITS → TriggersManager.ITriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock._isReady (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock._push (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock.eventProcessor (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunableEventBlock.validate (Runtime class dictionary)
- visual_script_client.player_blocks.TunableEventBlock — INHERITS → visual_script.block.Block (Runtime class __bases__)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.blockAspects (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onFinishScript (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — DECLARES_METHOD → visual_script_client.player_blocks.TunablePlayerVehicleEventBlock.onStartScript (Runtime class dictionary)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — INHERITS → visual_script.tunable_event_block.TunableEventBlock (Runtime class __bases__)
- visual_script_client.player_blocks.TunablePlayerVehicleEventBlock — INHERITS → visual_script_client.vehicle_common.TriggerListener (Runtime class __bases__)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.slotType (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — DECLARES_METHOD → visual_script_client.player_blocks.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script_client.player_blocks.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script_client.player_blocks — IMPORTS → Avatar (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → BigWorld (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → TriggersManager (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → gui.battle_control.controllers.consumables.equipment_ctrl (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → helpers (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → items.vehicles (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → typing (Runtime module namespace reference)
- visual_script_client.player_blocks — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:02Z | runtime_introspection | Read-only REPL inventory: 213 symbols and 245 relationships.
