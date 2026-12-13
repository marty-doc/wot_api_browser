# gui.battle_control.controllers.msgs_ctrl runtime API

- Module: gui.battle_control.controllers.msgs_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:09Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.msgs_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_CTRL_ID", 
    "BattleMessagesController", 
    "BattleMessagesPlayer", 
    "BattleReplay", 
    "BattleRoyaleBattleMessagesController", 
    "BattleRoyaleBattleMessagesPlayer", 
    "BigWorld", 
    "EPIC_BATTLE_KEYS", 
    "EpicBattleMessagesController", 
    "EpicBattleMessagesPlayer", 
    "Event", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "_ALLY_KILLED_SOUND", 
    "_AR_INDICES", 
    "_ATTACK_REASON_CODE", 
    "_BRBattleMessagesMixin", 
    "_ENEMY_KILLED_SOUND", 
    "_ENTITY_TYPE", 
    "_PLAYER_KILL_ALLY_SOUND", 
    "_PLAYER_KILL_ENEMY_SOUND", 
    "_getSpawnedBotMsgData", 
    "_isHideVehicleKilledMsg", 
    "absolute_import", 
    "createBattleMessagesCtrl", 
    "dependency", 
    "g_replayEvents", 
    "isHunterBot", 
    "isSpawnedBot", 
    "weakref"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.BATTLE_CTRL_ID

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

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_BattleMessagesController__getDamageInfo", 
    "_BattleMessagesController__getEntityString", 
    "_BattleMessagesController__getEntityStringDeathZone", 
    "_BattleMessagesController__getKillInfo", 
    "_BattleMessagesController__initSpecEntityStringFuncsByCode", 
    "_BattleMessagesController__specEntityStringByCode", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_attackReasonCodes", 
    "_battleCtx", 
    "_buffer", 
    "_eManager", 
    "_getAttackReasonCodes", 
    "_getEntityType", 
    "_isUIPopulated", 
    "getControllerID", 
    "onShowDestructibleEntityMessageByCode", 
    "onShowPlayerMessageByCode", 
    "onShowPlayerMessageByKey", 
    "onShowVehicleErrorByKey", 
    "onShowVehicleMessageByCode", 
    "onShowVehicleMessageByKey", 
    "onUIPopulated", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getDamageInfo

- Kind: method
- Signature: (self, avatar, code, entityID, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityString

- Kind: method
- Signature: (self, avatar, entityID, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone

- Kind: method
- Signature: (self, avatar, entityID, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getKillInfo

- Kind: method
- Signature: (self, avatar, targetID, attackerID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getAttackReasonCodes

- Kind: method
- Signature: (self, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getEntityType

- Kind: method
- Signature: (self, avatar, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.onUIPopulated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattleMessagesPlayer__onWatcherNotify", 
    "showAllyHitMessage", 
    "showDestructibleEntityDestroyedMessage", 
    "showInfoMessage", 
    "showVehicleDamageInfo", 
    "showVehicleError", 
    "showVehicleKilledMessage", 
    "showVehicleMessage", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify

- Kind: method
- Signature: (self, message, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage

- Kind: method
- Signature: (self, avatar, destructibleID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showInfoMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleDamageInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleError

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.startControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "showAllyHitMessage", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin", 
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "showAllyHitMessage", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin", 
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showAllyHitMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HAS_RESPAWNS", 
    "PHYSICAL_SECTOR", 
    "PLAYER_GROUP", 
    "RANK", 
    "getKeys", 
    "getSortingKeys"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS"
}

### gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getSortingKeys

- Kind: method
- Signature: (static=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS"
}

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_messageIsAllowedInEpicBattle", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesController"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController._messageIsAllowedInEpicBattle

- Kind: method
- Signature: (self, targetID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController"
}

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_messageIsAllowedInEpicBattle", 
    "showVehicleKilledMessage"
  ], 
  "bases": [
    "gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer"
  ]
}

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer._messageIsAllowedInEpicBattle

- Kind: method
- Signature: (self, targetID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer.showVehicleKilledMessage

- Kind: method
- Signature: (self, avatar, targetID, attackerID, equipmentID, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleController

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

### gui.battle_control.controllers.msgs_ctrl.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleController"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleController"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleController"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.msgs_ctrl._ALLY_KILLED_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_battleCtx", 
    "_getEntityType", 
    "_playerChangedTeam"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._getEntityType

- Kind: method
- Signature: (self, avatar, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin"
}

### gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._playerChangedTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin"
}

### gui.battle_control.controllers.msgs_ctrl._ENEMY_KILLED_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.msgs_ctrl._ENTITY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALLY", 
    "ENEMY", 
    "SELF", 
    "SUICIDE", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.msgs_ctrl._PLAYER_KILL_ALLY_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.msgs_ctrl._PLAYER_KILL_ENEMY_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.msgs_ctrl._getSpawnedBotMsgData

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.msgs_ctrl._isHideVehicleKilledMsg

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.msgs_ctrl.createBattleMessagesCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.msgs_ctrl.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.battle_control.controllers.msgs_ctrl.isHunterBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.msgs_ctrl.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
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

- gui.battle_control.controllers.msgs_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getDamageInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityString (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getEntityStringDeathZone (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__getKillInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._BattleMessagesController__initSpecEntityStringFuncsByCode (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getAttackReasonCodes (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController._getEntityType (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.onUIPopulated (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleDamageInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleError (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.showVehicleMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer._BattleMessagesPlayer__onWatcherNotify (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showDestructibleEntityDestroyedMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showInfoMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleDamageInfo (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleError (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.showVehicleMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.startControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesController — INHERITS → gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showAllyHitMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.BattleRoyaleBattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getKeys (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS.getSortingKeys (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EPIC_BATTLE_KEYS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController._messageIsAllowedInEpicBattle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesController — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesController (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer._messageIsAllowedInEpicBattle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer.showVehicleKilledMessage (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.EpicBattleMessagesPlayer — INHERITS → gui.battle_control.controllers.msgs_ctrl.BattleMessagesPlayer (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.msgs_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._getEntityType (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin — DECLARES_METHOD → gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin._playerChangedTeam (Runtime class dictionary)
- gui.battle_control.controllers.msgs_ctrl._BRBattleMessagesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl._ENTITY_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.msgs_ctrl — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.battle_control.controllers.msgs_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl — IMPORTS → Event (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.msgs_ctrl — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:09Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 97 relationships.
