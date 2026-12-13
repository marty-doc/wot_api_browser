# gui.battle_control.controllers.kill_cam_ctrl runtime API

- Module: gui.battle_control.controllers.kill_cam_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:08Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.kill_cam_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "DeathCamEvent", 
    "DistanceMarkerData", 
    "Enum", 
    "Event", 
    "GunMarkerData", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ImpactMarkerData", 
    "KillCamInfoMarkerType", 
    "KillCameraController", 
    "Math", 
    "ROUND_HALF_EVEN", 
    "_logger", 
    "absolute_import", 
    "decimal_round", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "typing"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BEFORE_SIMULATION", 
    "DEATH_CAM_HIDDEN", 
    "DEATH_CAM_SPECTATOR_MODE", 
    "DEATH_CAM_STATE", 
    "EventType", 
    "SIMULATION_EXCL_FADES", 
    "SIMULATION_INCL_FADES", 
    "State"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DistanceMarkerData(projectile, phaseDuration, impactPoint, isAttackerSpotted, mechanicsInfo)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "impactPoint", 
    "isAttackerSpotted", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DistanceMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DistanceMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.impactPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.isAttackerSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.mechanicsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.Enum"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GunMarkerData(projectile, phaseDuration, simulatedKillerGunInfo, projectileOrigin, mechanicsInfo)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "mechanicsInfo", 
    "phaseDuration", 
    "projectile", 
    "projectileOrigin", 
    "simulatedKillerGunInfo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GunMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GunMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.mechanicsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectileOrigin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.simulatedKillerGunInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleController"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleController"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleController"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImpactMarkerData(projectile, phaseDuration, impactType, victimIsNotSpotted, relativeArmor, causeOfDeath)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "causeOfDeath", 
    "impactType", 
    "phaseDuration", 
    "projectile", 
    "relativeArmor", 
    "victimIsNotSpotted"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImpactMarkerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImpactMarkerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.causeOfDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.impactType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.phaseDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.projectile

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.relativeArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.victimIsNotSpotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DISTANCE", 
    "GUN", 
    "HIDDEN", 
    "IMPACT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_KillCameraController__buildDistanceMarkerData", 
    "_KillCameraController__buildGunMarkerData", 
    "_KillCameraController__buildImpactMarkerData", 
    "_KillCameraController__guiSessionProvider", 
    "changeCameraState", 
    "changeKillCamModeState", 
    "getControllerID", 
    "killCamInterrupted", 
    "killCamModeActive", 
    "killCamModeEffectsPlaced", 
    "respawnRequested", 
    "simulationSceneActive", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildDistanceMarkerData

- Kind: method
- Signature: (self, projectile, phaseDuration, hasSpottedData, mechanicsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildGunMarkerData

- Kind: method
- Signature: (self, projectile, phaseDuration, simulatedKillerGunInfo, hasSpottedData, hasAttackerVehicle, unspottedOrigin, mechanicsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildImpactMarkerData

- Kind: method
- Signature: (self, projectile, phaseDuration, playerRelativeArmor, playerIsSpotted, causeOfDeath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeCameraState

- Kind: method
- Signature: (self, state, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeKillCamModeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamInterrupted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeActive

- Kind: method
- Signature: (self, unspottedOrigin, simulatedKillerGunInfo, projectile, phaseDurations, hasSpottedData, hasAttackerVehicle, playerRelativeArmor, playerIsSpotted, totalSceneDuration, causeOfDeath, mechanicsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeEffectsPlaced

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.respawnRequested

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.simulationSceneActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.kill_cam_ctrl.KillCameraController"
}

### gui.battle_control.controllers.kill_cam_ctrl.ROUND_HALF_EVEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.kill_cam_ctrl._logger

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

### gui.battle_control.controllers.kill_cam_ctrl.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.kill_cam_ctrl.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_control.controllers.kill_cam_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.DeathCamEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._make (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData._replace (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.impactPoint (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.isAttackerSpotted (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.phaseDuration (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData.projectile (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.DistanceMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.Enum — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.Enum._convert (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._make (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData._replace (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.mechanicsInfo (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.phaseDuration (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectile (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.projectileOrigin (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData.simulatedKillerGunInfo (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.GunMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._asdict (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._make (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData._replace (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.causeOfDeath (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.impactType (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.phaseDuration (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.projectile (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.relativeArmor (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — DECLARES_PROPERTY → gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData.victimIsNotSpotted (Runtime property descriptor)
- gui.battle_control.controllers.kill_cam_ctrl.ImpactMarkerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.KillCamInfoMarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildDistanceMarkerData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildGunMarkerData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController._KillCameraController__buildImpactMarkerData (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeCameraState (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.changeKillCamModeState (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamInterrupted (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeActive (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.killCamModeEffectsPlaced (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.respawnRequested (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.simulationSceneActive (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — DECLARES_METHOD → gui.battle_control.controllers.kill_cam_ctrl.KillCameraController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.kill_cam_ctrl.KillCameraController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.kill_cam_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.kill_cam_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl — IMPORTS → Math (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_control.controllers.kill_cam_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:08Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 93 relationships.
