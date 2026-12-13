# battleground.location_point_manager runtime API

- Module: battleground.location_point_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:02Z
- Symbols: 120
- Resources: 0

## Runtime symbols

### battleground.location_point_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "COMMAND_NAME_TO_LOCATION_MARKER_SUBTYPE", 
    "CallbackDelayer", 
    "CombatEquipmentManager", 
    "IBattleSessionProvider", 
    "LocationMarkerSubType", 
    "LocationPointData", 
    "LocationPointManager", 
    "MarkerType", 
    "Math", 
    "ResMgr", 
    "_ACTIONS", 
    "_AREA_VISUAL_SECTION", 
    "_CHECK_DISTANCE_CALLBACK_TIME", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_DIR_UP", 
    "_DISTANCE_FOR_MARKER_REMOVAL", 
    "_DYNAMIC_OBJECTS_CONFIG_FILE", 
    "_EquipmentAdapter", 
    "_STUN_AREA_DEFAULTS", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "g_locationPointManager", 
    "logging", 
    "makeCallbackWeak", 
    "namedtuple", 
    "range", 
    "viewitems", 
    "viewvalues"
  ]
}

### battleground.location_point_manager.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.location_point_manager.CallbackDelayer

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

### battleground.location_point_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

### battleground.location_point_manager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

### battleground.location_point_manager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

### battleground.location_point_manager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

### battleground.location_point_manager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

### battleground.location_point_manager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CallbackDelayer"
}

### battleground.location_point_manager.CombatEquipmentManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CombatEquipmentManager__calcBombsDistribution", 
    "_CombatEquipmentManager__delayedAreaDestroy", 
    "_CombatEquipmentManager__showMarkerCallback", 
    "_CombatEquipmentManager__triggerOnCombatEquipmentShot", 
    "createEquipmentSelectedArea", 
    "guiSessionProvider", 
    "handleKey", 
    "lastSmokeInfo", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "onCombatEquipmentShotLaunched", 
    "onSmoke", 
    "setEquipmentApplicationPoint", 
    "setGUIVisible", 
    "setVFXVisible", 
    "showCarpetBombing", 
    "showHittingArea", 
    "testArtyStrike", 
    "updatePlaneTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution

- Kind: method
- Signature: (bombsCnt, areaWidth, areaLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy

- Kind: method
- Signature: (self, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback

- Kind: method
- Signature: (self, eq, pos, direction, time, areaUID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot

- Kind: method
- Signature: (self, eventName, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.createEquipmentSelectedArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.lastSmokeInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.onCombatEquipmentShotLaunched

- Kind: method
- Signature: (self, equipmentID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.onSmoke

- Kind: method
- Signature: (self, smokeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.setEquipmentApplicationPoint

- Kind: method
- Signature: (self, equipmentID, point, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.setVFXVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.showCarpetBombing

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.showHittingArea

- Kind: method
- Signature: (self, equipmentID, pos, direction, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.testArtyStrike

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.CombatEquipmentManager.updatePlaneTrajectory

- Kind: method
- Signature: (self, planeTrajectory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.CombatEquipmentManager"
}

### battleground.location_point_manager.IBattleSessionProvider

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

### battleground.location_point_manager.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.IBattleSessionProvider"
}

### battleground.location_point_manager.LocationMarkerSubType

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

### battleground.location_point_manager.LocationPointData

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

### battleground.location_point_manager.LocationPointManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_LocationPointManager__addVisualisationArea", 
    "_LocationPointManager__checkDistanceForRepliersCB", 
    "_LocationPointManager__createArea", 
    "_LocationPointManager__getAreaParamsConfig", 
    "_LocationPointManager__onPrereqsLoaded", 
    "_LocationPointManager__onRemoveCommandReceived", 
    "_LocationPointManager__onReplyFeedbackReceived", 
    "_LocationPointManager__removeMarkedArea", 
    "activate", 
    "addLocationPoint", 
    "deactivate", 
    "getLocationPointData", 
    "getRepliablePoints", 
    "loadPrerequisites", 
    "markedAreas", 
    "sessionProvider", 
    "setGUIVisible"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__addVisualisationArea

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__checkDistanceForRepliersCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__createArea

- Kind: method
- Signature: (self, position, visualisationParams, areaIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__getAreaParamsConfig

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__onPrereqsLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__onReplyFeedbackReceived

- Kind: method
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager._LocationPointManager__removeMarkedArea

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.addLocationPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.getLocationPointData

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.getRepliablePoints

- Kind: method
- Signature: (self, currPlayerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.loadPrerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.markedAreas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.LocationPointManager.setGUIVisible

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battleground.location_point_manager.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.MarkerType"
}

### battleground.location_point_manager._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### battleground.location_point_manager._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._ACTIONS"
}

### battleground.location_point_manager._CHECK_DISTANCE_CALLBACK_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.location_point_manager._DEFAULT_ACTIVE_COMMAND_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.location_point_manager._DISTANCE_FOR_MARKER_REMOVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### battleground.location_point_manager._DYNAMIC_OBJECTS_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battleground.location_point_manager._EquipmentAdapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_EquipmentAdapter(areaWidth, areaLength, areaVisual, areaColor, areaMarker)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaColor", 
    "areaLength", 
    "areaMarker", 
    "areaVisual", 
    "areaWidth"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.location_point_manager._EquipmentAdapter._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _EquipmentAdapter object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _EquipmentAdapter object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter.areaColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter.areaLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter.areaMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter.areaVisual

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._EquipmentAdapter.areaWidth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager._EquipmentAdapter"
}

### battleground.location_point_manager._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### battleground.location_point_manager.g_locationPointManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

### battleground.location_point_manager.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.location_point_manager.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.location_point_manager.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### battleground.location_point_manager.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.range"
}

### battleground.location_point_manager.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.range"
}

### battleground.location_point_manager.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.location_point_manager.range"
}

### battleground.location_point_manager.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.range"
}

### battleground.location_point_manager.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.range"
}

### battleground.location_point_manager.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.location_point_manager.range"
}

### battleground.location_point_manager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battleground.location_point_manager.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- battleground.location_point_manager.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager.CallbackDelayer — DECLARES_METHOD → battleground.location_point_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer — DECLARES_METHOD → battleground.location_point_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer — DECLARES_METHOD → battleground.location_point_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer — DECLARES_METHOD → battleground.location_point_manager.CallbackDelayer.destroy (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer — DECLARES_METHOD → battleground.location_point_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer — DECLARES_METHOD → battleground.location_point_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- battleground.location_point_manager.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__calcBombsDistribution (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__delayedAreaDestroy (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__showMarkerCallback (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager._CombatEquipmentManager__triggerOnCombatEquipmentShot (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.createEquipmentSelectedArea (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.handleKey (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.onBecomeNonPlayer (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.onBecomePlayer (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.onCombatEquipmentShotLaunched (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.onSmoke (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.setEquipmentApplicationPoint (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.setGUIVisible (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.setVFXVisible (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.showCarpetBombing (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.showHittingArea (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.testArtyStrike (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_METHOD → battleground.location_point_manager.CombatEquipmentManager.updatePlaneTrajectory (Runtime class dictionary)
- battleground.location_point_manager.CombatEquipmentManager — DECLARES_PROPERTY → battleground.location_point_manager.CombatEquipmentManager.lastSmokeInfo (Runtime property descriptor)
- battleground.location_point_manager.CombatEquipmentManager — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_METHOD → battleground.location_point_manager.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_PROPERTY → battleground.location_point_manager.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_PROPERTY → battleground.location_point_manager.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_PROPERTY → battleground.location_point_manager.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_PROPERTY → battleground.location_point_manager.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_PROPERTY → battleground.location_point_manager.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider — DECLARES_PROPERTY → battleground.location_point_manager.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.location_point_manager.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager.LocationMarkerSubType — INHERITS → enum.Enum (Runtime class __bases__)
- battleground.location_point_manager.LocationPointData — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__addVisualisationArea (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__checkDistanceForRepliersCB (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__createArea (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__getAreaParamsConfig (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__onPrereqsLoaded (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__onRemoveCommandReceived (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__onReplyFeedbackReceived (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager._LocationPointManager__removeMarkedArea (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.activate (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.addLocationPoint (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.deactivate (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.getLocationPointData (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.getRepliablePoints (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.loadPrerequisites (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_METHOD → battleground.location_point_manager.LocationPointManager.setGUIVisible (Runtime class dictionary)
- battleground.location_point_manager.LocationPointManager — DECLARES_PROPERTY → battleground.location_point_manager.LocationPointManager.markedAreas (Runtime property descriptor)
- battleground.location_point_manager.LocationPointManager — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.location_point_manager.MarkerType — DECLARES_METHOD → battleground.location_point_manager.MarkerType.getEnumValueByName (Runtime class dictionary)
- battleground.location_point_manager.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.getActionName (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.isBattleChatAction (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.isUnitChatAction (Runtime class dictionary)
- battleground.location_point_manager._ACTIONS — DECLARES_METHOD → battleground.location_point_manager._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_METHOD → battleground.location_point_manager._EquipmentAdapter._asdict (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_METHOD → battleground.location_point_manager._EquipmentAdapter._make (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_METHOD → battleground.location_point_manager._EquipmentAdapter._replace (Runtime class dictionary)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_PROPERTY → battleground.location_point_manager._EquipmentAdapter.areaColor (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_PROPERTY → battleground.location_point_manager._EquipmentAdapter.areaLength (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_PROPERTY → battleground.location_point_manager._EquipmentAdapter.areaMarker (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_PROPERTY → battleground.location_point_manager._EquipmentAdapter.areaVisual (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter — DECLARES_PROPERTY → battleground.location_point_manager._EquipmentAdapter.areaWidth (Runtime property descriptor)
- battleground.location_point_manager._EquipmentAdapter — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.location_point_manager.range — DECLARES_METHOD → battleground.location_point_manager.range._newrange__getitem_slice (Runtime class dictionary)
- battleground.location_point_manager.range — DECLARES_METHOD → battleground.location_point_manager.range.count (Runtime class dictionary)
- battleground.location_point_manager.range — DECLARES_METHOD → battleground.location_point_manager.range.index (Runtime class dictionary)
- battleground.location_point_manager.range — DECLARES_PROPERTY → battleground.location_point_manager.range.start (Runtime property descriptor)
- battleground.location_point_manager.range — DECLARES_PROPERTY → battleground.location_point_manager.range.step (Runtime property descriptor)
- battleground.location_point_manager.range — DECLARES_PROPERTY → battleground.location_point_manager.range.stop (Runtime property descriptor)
- battleground.location_point_manager.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- battleground.location_point_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.location_point_manager — EXPOSES_RUNTIME_INSTANCE → battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- battleground.location_point_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.location_point_manager — IMPORTS → Math (Runtime module namespace reference)
- battleground.location_point_manager — IMPORTS → ResMgr (Runtime module namespace reference)
- battleground.location_point_manager — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- battleground.location_point_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.location_point_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:16Z | runtime_introspection | Read-only REPL inventory: 120 symbols and 116 relationships.
