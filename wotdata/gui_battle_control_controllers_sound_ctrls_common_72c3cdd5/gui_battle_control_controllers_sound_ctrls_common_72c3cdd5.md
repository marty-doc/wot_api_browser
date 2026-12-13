# gui.battle_control.controllers.sound_ctrls.common runtime API

- Module: gui.battle_control.controllers.sound_ctrls.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:22Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.sound_ctrls.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BaseEfficiencySoundPlayer", 
    "BattleReplay", 
    "BigWorld", 
    "EquipmentComponentSoundPlayer", 
    "EventsSubscriber", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "IShotsResultSoundController", 
    "ShotsResultSoundController", 
    "SoundGroups", 
    "SoundPlayer", 
    "SoundPlayersBattleController", 
    "SoundPlayersController", 
    "VHF", 
    "VehicleStateSoundPlayer", 
    "absolute_import", 
    "dependency", 
    "isPlayerAvatar", 
    "nextTick", 
    "typing"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseEfficiencySoundPlayer__sessionProvider", 
    "_onEfficiencyReceived", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._onEfficiencyReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_EquipmentComponentSoundPlayer__eventsSubscriber", 
    "_EquipmentComponentSoundPlayer__onVehicleControlling", 
    "_EquipmentComponentSoundPlayer__sessionProvider", 
    "_getComponentName", 
    "_getEquipmentName", 
    "_onEquipmentComponentUpdated", 
    "_stopSounds", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getComponentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getEquipmentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated

- Kind: method
- Signature: (self, equipmentName, vehicleID, equipmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._stopSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

### gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleController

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

### gui.battle_control.controllers.sound_ctrls.common.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider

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

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider"
}

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getVehicleHitResultSound"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestShotResultSound

- Kind: method
- Signature: (self, currBest, newSoundName, otherData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ENEMY_AND_CHASSIS_DAMAGED_BY_PROJECTILE", 
    "ENEMY_AND_GUN_DAMAGED_BY_PROJECTILE", 
    "ENEMY_DAMAGED_BY_DIRECT_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_DAMAGED_BY_NOT_PIERCING", 
    "ENEMY_DAMAGED_BY_PROJECTILE", 
    "ENEMY_NOT_DAMAGED_AND_NOT_PIERCED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_NOT_DAMAGED_BY_NEAR_EXPLOSION", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_CHASSIS_DAMAGED", 
    "ENEMY_NOT_DAMAGED_NO_ATTEMPT_AND_GUN_DAMAGED", 
    "ENEMY_RICOCHET", 
    "_ARMOR_SCREEN_FLAGS", 
    "_DEFAULT_EVENT_PREFIX", 
    "_FREQUENT_EVENT_PREFIX", 
    "_SHOT_RESULT_SOUND_PRIORITIES", 
    "_ShotsResultSoundController__invalidateCurrentVehicle", 
    "_ShotsResultSoundController__sessionProvider", 
    "getBestShotResultSound", 
    "getBestSoundEventName", 
    "getControllerID", 
    "getVehicleHitResultSound", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "skeletons.gui.sounds.IShotsResultSoundController"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestShotResultSound

- Kind: method
- Signature: (self, currBest, newSoundName, otherData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestSoundEventName

- Kind: method
- Signature: (self, bestSound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getVehicleHitResultSound

- Kind: method
- Signature: (self, enemyVehID, hitFlags, enemiesHitCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_playSound2D", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._playSound2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SoundPlayersBattleController__destroyPlayers", 
    "_initializeSoundPlayers", 
    "_startPlayers", 
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._initializeSoundPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._startPlayers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
}

### gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
}

### gui.battle_control.controllers.sound_ctrls.common.VHF

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ARMOR_WITH_ZERO_DF_NOT_PIERCED_BY_PROJECTILE", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_EXPLOSION", 
    "ARMOR_WITH_ZERO_DF_PIERCED_BY_PROJECTILE", 
    "ATTACK_IS_COMPRESSION", 
    "ATTACK_IS_DIRECT_PROJECTILE", 
    "ATTACK_IS_EXTERNAL_EXPLOSION", 
    "ATTACK_IS_RICOCHET_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_EXPLOSION", 
    "CHASSIS_DAMAGED_BY_PROJECTILE", 
    "CHASSIS_DAMAGED_BY_RAMMING", 
    "DEVICE_DAMAGED_BY_EXPLOSION", 
    "DEVICE_DAMAGED_BY_PROJECTILE", 
    "DEVICE_NOT_PIERCED_BY_PROJECTILE", 
    "DEVICE_PIERCED_BY_EXPLOSION", 
    "DEVICE_PIERCED_BY_PROJECTILE", 
    "FIRE_STARTED", 
    "GUN_DAMAGED_BY_EXPLOSION", 
    "GUN_DAMAGED_BY_PROJECTILE", 
    "HAS_DESTRUCTIBLE_TARGET", 
    "IS_ANY_DAMAGE_MASK", 
    "IS_ANY_IMPACT_MASK", 
    "IS_ANY_PIERCING_BY_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_DAMAGE_PROJECTILE_MASK", 
    "IS_ANY_PIERCING_MASK", 
    "IS_SHELL_HIT_TO_VEHICLE_MASK", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_NOT_PIERCED_WITH_DAMAGE_BY_PROJECTILE", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_EXPLOSION", 
    "MATERIAL_WITH_POSITIVE_DF_PIERCED_BY_PROJECTILE", 
    "RICOCHET", 
    "STUN_STARTED", 
    "VEHICLE_KILLED", 
    "VEHICLE_WAS_DEAD_BEFORE_ATTACK", 
    "_binFlagNamesByVals"
  ], 
  "bases": [
    "constants.BIN_FLAGS"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "_sessionProvider", 
    "_subscribe", 
    "_unsubscribe"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayer"
  ]
}

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
}

### gui.battle_control.controllers.sound_ctrls.common.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.sound_ctrls.common.nextTick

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

- gui.battle_control.controllers.sound_ctrls.common.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getComponentName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._getEquipmentName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer._stopSounds (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.sound_ctrls.common.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.IShotsResultSoundController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController._ShotsResultSoundController__invalidateCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestShotResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getBestSoundEventName (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.getVehicleHitResultSound (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.ShotsResultSoundController — INHERITS → skeletons.gui.sounds.IShotsResultSoundController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._SoundPlayersBattleController__destroyPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._initializeSoundPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController._startPlayers (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersBattleController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._playSound2D (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.destroy (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer.init (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.SoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.VHF — INHERITS → constants.BIN_FLAGS (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer — DECLARES_METHOD → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- gui.battle_control.controllers.sound_ctrls.common — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.sound_ctrls.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:12Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 97 relationships.
