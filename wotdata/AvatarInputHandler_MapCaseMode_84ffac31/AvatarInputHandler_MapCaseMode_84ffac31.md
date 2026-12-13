# AvatarInputHandler.MapCaseMode runtime API

- Module: AvatarInputHandler.MapCaseMode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:23Z
- Symbols: 322
- Resources: 0

## Runtime symbols

### AvatarInputHandler.MapCaseMode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "AIMING_MODE", 
    "AimingSystems", 
    "AracdeMinefieldControleMode", 
    "ArcadeCamera", 
    "ArcadeCameraState", 
    "ArcadeEquipmentConfigReader", 
    "ArcadeMapCaseControlMode", 
    "AreaOfEffectEquipment", 
    "ArtilleryEquipment", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CombatSelectedArea", 
    "CommandMapping", 
    "EPIC_SOUND", 
    "EpicMapCaseControlMode", 
    "GUI", 
    "GUN_MARKER_TYPE", 
    "GunMarkerInfo", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "Keys", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAP_CASE_MODES", 
    "MapCaseControlMode", 
    "MapCaseControlModeBase", 
    "Math", 
    "NONE_INDEX", 
    "SERVER_TICK_LENGTH", 
    "SoundGroups", 
    "StrategicCamera", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "Vector2", 
    "Vector3", 
    "_ArcadeBomberStrikeSelector", 
    "_ArcadeFLMinesSelector", 
    "_AreaStrikeSelector", 
    "_ArenaBoundArtilleryStrikeSelector", 
    "_ArenaBoundsAreaStrikeSelector", 
    "_ArtilleryStrikeSelector", 
    "_BomberStrikeSelector", 
    "_CannonStrikeSelector", 
    "_DEFAULT_STRIKE_DIRECTION", 
    "_DefaultStrikeSelector", 
    "_DirectionalAreaStrikeSelector", 
    "_FLMinesSensor", 
    "_ReconStrikeSelector", 
    "_STRIKE_SELECTORS", 
    "_SmokeStrikeSelector", 
    "_VehiclesSelector", 
    "_logger", 
    "absolute_import", 
    "activateMapCase", 
    "artefacts", 
    "dependency", 
    "gun_marker_ctrl", 
    "importClass", 
    "listvalues", 
    "logging", 
    "makeIntCompactDescrByID", 
    "turnOffMapCase", 
    "vehs_core", 
    "weakref"
  ]
}

### AvatarInputHandler.MapCaseMode.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
  ]
}

### AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode"
}

### AvatarInputHandler.MapCaseMode.ArcadeCameraState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ArcadeCameraState(camDist, zoomSwitcherState)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "camDist", 
    "zoomSwitcherState"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.MapCaseMode.ArcadeCameraState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

### AvatarInputHandler.MapCaseMode.ArcadeCameraState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ArcadeCameraState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

### AvatarInputHandler.MapCaseMode.ArcadeCameraState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ArcadeCameraState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

### AvatarInputHandler.MapCaseMode.ArcadeCameraState.camDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

### AvatarInputHandler.MapCaseMode.ArcadeCameraState.zoomSwitcherState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeCameraState"
}

### AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SHARED_ARCADE_SLOTS", 
    "initArcadeInformation", 
    "readArcadeInformation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.initArcadeInformation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader"
}

### AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.readArcadeInformation

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader"
}

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getCameraDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getPreferedPositionOnQuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._initCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_readActionConfig", 
    "_readConfig", 
    "actionsConfig", 
    "applyRadiusVisible", 
    "areaAccurateCollision", 
    "areaColor", 
    "areaColorBlind", 
    "areaLength", 
    "areaRadius", 
    "areaShow", 
    "areaUsedPrefab", 
    "areaVisibleToEnemies", 
    "areaVisual", 
    "areaWidth", 
    "arenaAimLimits", 
    "attackerType", 
    "cameraPivotPosMax", 
    "cameraPivotPosMin", 
    "consumeAmmo", 
    "cooldownFactors", 
    "cooldownTime", 
    "delay", 
    "disableAllyDamage", 
    "duration", 
    "effects", 
    "explodeDestructible", 
    "lifetime", 
    "longDescription", 
    "longFilterAlert", 
    "markers", 
    "maxApplyRadius", 
    "minApplyRadius", 
    "noOwner", 
    "prepareTime", 
    "setUnavailableAfterAmmoLeft", 
    "sharedCooldownTime", 
    "shortDescription", 
    "shotEffect", 
    "shotSoundPreDelay", 
    "shotsNumber", 
    "tooltipIdentifiers", 
    "wwsoundEquipmentUsed", 
    "wwsoundShot"
  ], 
  "bases": [
    "items.artefacts.Equipment", 
    "items.artefacts.TooltipConfigReader", 
    "items.artefacts.SharedCooldownConsumableConfigReader", 
    "items.artefacts.ArcadeEquipmentConfigReader", 
    "items.artefacts.EffectsConfigReader", 
    "items.artefacts.MarkersConfigReader"
  ]
}

### AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readActionConfig

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment"
}

### AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment"
}

### AvatarInputHandler.MapCaseMode.ArtilleryEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "launchVelocity"
  ], 
  "bases": [
    "BigWorld.UserDataObject"
  ]
}

### AvatarInputHandler.MapCaseMode.ArtilleryEquipment.launchVelocity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.ArtilleryEquipment"
}

### AvatarInputHandler.MapCaseMode.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.CallbackDelayer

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

### AvatarInputHandler.MapCaseMode.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

### AvatarInputHandler.MapCaseMode.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

### AvatarInputHandler.MapCaseMode.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

### AvatarInputHandler.MapCaseMode.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

### AvatarInputHandler.MapCaseMode.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

### AvatarInputHandler.MapCaseMode.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CallbackDelayer"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addLine", 
    "area", 
    "destroy", 
    "enableAccurateCollision", 
    "enableWaterCollision", 
    "pointInside", 
    "pointInsideCircle", 
    "position", 
    "relocate", 
    "setColor", 
    "setConstrainToArenaBounds", 
    "setGUIVisible", 
    "setMaxHeight", 
    "setNextPosition", 
    "setOverTerrainOffset", 
    "setSelectingDirection", 
    "setup", 
    "setupDefault", 
    "update", 
    "updateSize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.addLine

- Kind: method
- Signature: (self, position, color, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableAccurateCollision

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableWaterCollision

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInside

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInsideCircle

- Kind: method
- Signature: (self, point, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.relocate

- Kind: method
- Signature: (self, position, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setColor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setConstrainToArenaBounds

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setMaxHeight

- Kind: method
- Signature: (self, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setNextPosition

- Kind: method
- Signature: (self, nextPosition, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setOverTerrainOffset

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setSelectingDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setup

- Kind: method
- Signature: (self, position, direction, size, visualPath, color, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.setupDefault

- Kind: method
- Signature: (self, position, direction, size, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.CombatSelectedArea.updateSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.CombatSelectedArea"
}

### AvatarInputHandler.MapCaseMode.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.EpicMapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MODE_NAME"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
  ]
}

### AvatarInputHandler.MapCaseMode.GUN_MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GunMarkerInfo(gunInstallationIndex, gunIndex, position, direction, size, dualAccSize, sizeOffset, collData)

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "collData", 
    "direction", 
    "dualAccSize", 
    "gunIndex", 
    "gunInstallationIndex", 
    "position", 
    "size", 
    "sizeOffset"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GunMarkerInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GunMarkerInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.collData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.dualAccSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunInstallationIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.GunMarkerInfo.sizeOffset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.GunMarkerInfo"
}

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider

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

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IBattleSessionProvider"
}

### AvatarInputHandler.MapCaseMode.IControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.IControlMode"
}

### AvatarInputHandler.MapCaseMode.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.MapCaseMode.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.MapCaseMode.MapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MODE_NAME", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._getCameraDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._getPreferedPositionOnQuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlMode._initCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlMode"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "MODE_NAME", 
    "_AIM_MODE", 
    "_DISTANCE", 
    "_MODE_NAME", 
    "_MapCaseControlModeBase__getDesiredShotPoint", 
    "_MapCaseControlModeBase__tick", 
    "_PREFERED_POSITION", 
    "_ZOOMSWICHER_STATE", 
    "_clearAimingLimits", 
    "_createCamera", 
    "_dynamicObjectsCache", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera", 
    "_processSelection", 
    "_setAimingLimits", 
    "acceptsArcadeState", 
    "activateEquipment", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "deactivateCallback", 
    "destroy", 
    "disable", 
    "enable", 
    "equipmentID", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isManualBind", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "prevCtlMode", 
    "setAimingMode", 
    "setGUIVisible", 
    "turnOff", 
    "updateGunMarker"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._clearAimingLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getCameraDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getPreferedPositionOnQuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._initCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._setAimingLimits

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.acceptsArcadeState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.activateEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.equipmentID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.turnOff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
}

### AvatarInputHandler.MapCaseMode.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.MapCaseMode.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.MapCaseMode.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.MapCaseMode.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector2"
}

### AvatarInputHandler.MapCaseMode.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.MapCaseMode.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.MapCaseMode.Vector3"
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ArcadeBomberStrikeSelector__intersected", 
    "_ArcadeBomberStrikeSelector__updateDirection", 
    "destroy", 
    "processHover", 
    "processSelection", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__updateDirection

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processHover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ArcadeFLMinesSelector__checkIntersectMines", 
    "_ArcadeFLMinesSelector__minesIntersected", 
    "destroy", 
    "processSelection", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._FLMinesSensor"
  ]
}

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__checkIntersectMines

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__minesIntersected

- Kind: method
- Signature: (self, mines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

### AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AreaStrikeSelector__areaUpdate", 
    "_enableWaterCollision", 
    "_getAreaSize", 
    "destroy", 
    "processHover", 
    "processReplayHover", 
    "processSelection", 
    "setGUIVisible", 
    "writeStateToReplay"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector._AreaStrikeSelector__areaUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector._enableWaterCollision

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector._getAreaSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processHover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processReplayHover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._AreaStrikeSelector.writeStateToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenaBoundArtilleryStrikeSelector__intersected", 
    "_getRadius", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._getRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_enableAccurateCollision", 
    "_enableWaterCollision", 
    "_updateOutFromBoundsPosition", 
    "_updatePositionsAndVisibility", 
    "_validatePosition", 
    "destroy", 
    "processHover", 
    "processSelection", 
    "setGUIVisible"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableAccurateCollision

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableWaterCollision

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updateOutFromBoundsPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updatePositionsAndVisibility

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._validatePosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processHover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ArtilleryStrikeSelector__intersected", 
    "_ArtilleryStrikeSelector__markerForceUpdate", 
    "_createMarker", 
    "destroy", 
    "onRecreateDevice", 
    "processHover", 
    "processReplayHover", 
    "processSelection", 
    "setGUIVisible", 
    "tick", 
    "writeStateToReplay"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__markerForceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._createMarker

- Kind: method
- Signature: (self, myArtyEquipment, areaRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processHover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processReplayHover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.writeStateToReplay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BomberStrikeSelector__intersected", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector._BomberStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._BomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._BomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._BomberStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._BomberStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._CannonStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createMarker"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._CannonStrikeSelector._createMarker

- Kind: method
- Signature: (self, myArtyEquipment, areaRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._CannonStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DefaultStrikeSelector__tick", 
    "_TICK_DELAY", 
    "destroy", 
    "onRecreateDevice", 
    "processHover", 
    "processReplayHover", 
    "processSelection", 
    "setGUIVisible", 
    "tick"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector._DefaultStrikeSelector__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processHover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processReplayHover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "destroy", 
    "processHover", 
    "processSelection"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._AreaStrikeSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processHover

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._FLMinesSensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_sessionProvider", 
    "destroy", 
    "isIntersectMine"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode._FLMinesSensor.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._FLMinesSensor"
}

### AvatarInputHandler.MapCaseMode._FLMinesSensor.isIntersectMine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._FLMinesSensor"
}

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ReconStrikeSelector__intersected", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._AreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector._ReconStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ReconStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ReconStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._ReconStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._ReconStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SmokeStrikeSelector__intersected", 
    "destroy", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector._SmokeStrikeSelector__intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._SmokeStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._SmokeStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._SmokeStrikeSelector"
}

### AvatarInputHandler.MapCaseMode._VehiclesSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehiclesSelector__clearEdgedVehicles", 
    "_VehiclesSelector__onVehicleLeaveWorld", 
    "_validateVehicle", 
    "destroy", 
    "highlightVehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__clearEdgedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

### AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

### AvatarInputHandler.MapCaseMode._VehiclesSelector._validateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

### AvatarInputHandler.MapCaseMode._VehiclesSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

### AvatarInputHandler.MapCaseMode._VehiclesSelector.highlightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.MapCaseMode._VehiclesSelector"
}

### AvatarInputHandler.MapCaseMode._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AvatarInputHandler.MapCaseMode.activateMapCase

- Kind: function
- Signature: (equipmentID, deactivateCallback, controlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.MapCaseMode.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.MapCaseMode.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.MapCaseMode.makeIntCompactDescrByID

- Kind: function
- Signature: (itemTypeName, nationID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.MapCaseMode.turnOffMapCase

- Kind: function
- Signature: (equipmentID, controlMode)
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

- AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.AracdeMinefieldControleMode — INHERITS → AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeCameraState._asdict (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeCameraState._make (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeCameraState._replace (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.ArcadeCameraState.camDist (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.ArcadeCameraState.zoomSwitcherState (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.ArcadeCameraState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.initArcadeInformation (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader.readArcadeInformation (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeEquipmentConfigReader — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode._initCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.ArcadeMapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readActionConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment._readConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — INHERITS → items.artefacts.ArcadeEquipmentConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — INHERITS → items.artefacts.EffectsConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — INHERITS → items.artefacts.MarkersConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — INHERITS → items.artefacts.SharedCooldownConsumableConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.AreaOfEffectEquipment — INHERITS → items.artefacts.TooltipConfigReader (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.ArtilleryEquipment — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.ArtilleryEquipment.launchVelocity (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.ArtilleryEquipment — INHERITS → BigWorld.UserDataObject (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.addLine (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableAccurateCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.enableWaterCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInside (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.pointInsideCircle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.relocate (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setColor (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setConstrainToArenaBounds (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setMaxHeight (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setNextPosition (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setOverTerrainOffset (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setSelectingDirection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setup (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.setupDefault (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.update (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.CombatSelectedArea.updateSize (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.CombatSelectedArea.area (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.CombatSelectedArea.position (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.CombatSelectedArea — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.EpicMapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlMode (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.GUN_MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.GunMarkerInfo._asdict (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.GunMarkerInfo._make (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.GunMarkerInfo._replace (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.collData (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.direction (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.dualAccSize (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunIndex (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.gunInstallationIndex (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.position (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.size (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.GunMarkerInfo.sizeOffset (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.GunMarkerInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._MapCaseControlModeBase__tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._clearAimingLimits (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._initCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase._setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.activateEquipment (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.create (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.disable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.enable (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isManualBind (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.turnOff (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.acceptsArcadeState (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.aimingMode (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.camera (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.equipmentID (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase.isEnabled (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.MapCaseControlModeBase — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.MapCaseControlMode._initCamera (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.MapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_METHOD → AvatarInputHandler.MapCaseMode.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.MapCaseMode.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.MapCaseMode.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector._ArcadeBomberStrikeSelector__updateDirection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__checkIntersectMines (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector._ArcadeFLMinesSelector__minesIntersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArcadeFLMinesSelector — INHERITS → AvatarInputHandler.MapCaseMode._FLMinesSensor (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector._AreaStrikeSelector__areaUpdate (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector._enableWaterCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector._getAreaSize (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processReplayHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._AreaStrikeSelector.writeStateToReplay (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._AreaStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._ArenaBoundArtilleryStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector._getRadius (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableAccurateCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._enableWaterCollision (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updateOutFromBoundsPosition (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._updatePositionsAndVisibility (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector._validatePosition (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArenaBoundsAreaStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._AreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._ArtilleryStrikeSelector__markerForceUpdate (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector._createMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processReplayHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector.writeStateToReplay (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._BomberStrikeSelector._BomberStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._BomberStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._BomberStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._BomberStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._CannonStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._CannonStrikeSelector._createMarker (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._CannonStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArtilleryStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector._DefaultStrikeSelector__tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processReplayHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DefaultStrikeSelector — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processHover (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector.processSelection (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._AreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._FLMinesSensor — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._FLMinesSensor.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._FLMinesSensor — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._FLMinesSensor.isIntersectMine (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._FLMinesSensor — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ReconStrikeSelector._ReconStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ReconStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._ReconStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._AreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._ReconStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._SmokeStrikeSelector._SmokeStrikeSelector__intersected (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._SmokeStrikeSelector.tick (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._DirectionalAreaStrikeSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._SmokeStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode._VehiclesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__clearEdgedVehicles (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._VehiclesSelector._VehiclesSelector__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._VehiclesSelector._validateVehicle (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._VehiclesSelector.destroy (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector — DECLARES_METHOD → AvatarInputHandler.MapCaseMode._VehiclesSelector.highlightVehicles (Runtime class dictionary)
- AvatarInputHandler.MapCaseMode._VehiclesSelector — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.MapCaseMode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.MapCaseMode — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → TriggersManager (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → items.artefacts (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → items.vehicles (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.MapCaseMode — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:39Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 341 relationships.
- 2026-12-13T12:14:23Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 341 relationships.
