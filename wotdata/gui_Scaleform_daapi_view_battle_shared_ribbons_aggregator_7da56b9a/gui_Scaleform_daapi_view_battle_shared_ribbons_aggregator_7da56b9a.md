# gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:23Z
- Symbols: 331
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 116, 
  "attribute_names": [
    "ATTACK_REASON", 
    "BATTLE_EFFICIENCY_TYPES", 
    "BattleReplay", 
    "DAMAGE_SOURCE", 
    "DAMAGE_SOURCE_TYPES", 
    "Event", 
    "FEEDBACK_EVENT_ID", 
    "IBattleSessionProvider", 
    "ROLE_TYPE", 
    "RibbonsAggregator", 
    "RibbonsAggregatorPlayer", 
    "SequenceIDGenerator", 
    "VEHICLE_VIEW_STATE", 
    "_ACCUMULATED_RIBBON_TYPES", 
    "_AirStrikeDamageRibbon", 
    "_ArtilleryCriticalHitRibbon", 
    "_ArtilleryDamageRibbon", 
    "_ArtilleryFireHitRibbon", 
    "_ArtilleryHitRibbon", 
    "_ArtilleryReceivedDamageHitRibbon", 
    "_ArtilleryReceivedFireHitRibbon", 
    "_AssistRibbonClassFactory", 
    "_BET", 
    "_BaseCaptureBlocked", 
    "_BaseCaptureRibbon", 
    "_BaseDefenceRibbon", 
    "_BasePointsRibbon", 
    "_BattleshipRibbon", 
    "_BlockedDamageRibbon", 
    "_BombersFireHitRibbon", 
    "_BombersHitRibbon", 
    "_BombersReceivedCriticalHitRibbon", 
    "_BombersReceivedDamageHitRibbon", 
    "_BombersReceivedFireHitRibbon", 
    "_CausedDamageRibbon", 
    "_CriticalHitRibbon", 
    "_CriticalRibbonClassFactory", 
    "_DamageRibbonClassFactory", 
    "_DealtDamageByClingBrander", 
    "_DealtDamageByCorrodingShot", 
    "_DealtDamageByFireCircle", 
    "_DealtDamageByThunderStrike", 
    "_DeathZoneRibbon", 
    "_EnemiesStunRibbon", 
    "_EnemyDetectionRibbon", 
    "_EnemyKillRibbon", 
    "_EpicAbilityAssist", 
    "_EpicBaseRibbon", 
    "_EpicDefenderBonus", 
    "_EpicDestructibleDamaged", 
    "_EpicDestructibleDestroyed", 
    "_EpicDestructiblesDefended", 
    "_EpicEnemySectorCapturedRibbon", 
    "_EpicRecoveryRibbon", 
    "_FEEDBACK_EVENTS_TO_IGNORE", 
    "_FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "_FireHitRibbon", 
    "_FortArtilleryHitRibbon", 
    "_FortArtilleryReceivedCriticalHitRibbon", 
    "_FortArtilleryReceivedDamageHitRibbon", 
    "_HERocketDamageRibbon", 
    "_MinefieldDamageRibbon", 
    "_MinefieldZoneRibbon", 
    "_MultiTargetsRibbon", 
    "_MultiVehicleRibbon", 
    "_NOT_CACHED_RIBBON_TYPES", 
    "_PerkRibbon", 
    "_RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_RIBBON_TYPES_EXCLUDED_IF_KILL_RIBBON", 
    "_RIBBON_TYPES_EXCLUDED_IN_POSTMORTEM", 
    "_RadioAssistRibbon", 
    "_RamHitRibbon", 
    "_ReceivedBerserkerHitRibbon", 
    "_ReceivedByAirStrikeRibbon", 
    "_ReceivedByArtilleryRibbon", 
    "_ReceivedByClingBranderRibbon", 
    "_ReceivedByDamagingCorrodingShotRibbon", 
    "_ReceivedByDamagingSmokeRibbon", 
    "_ReceivedByDamagingThunderStrikeRibbon", 
    "_ReceivedByFireCircleRibbon", 
    "_ReceivedByHealthAddedRibbon", 
    "_ReceivedByMinefieldRibbon", 
    "_ReceivedBySpawnedBotHitRibbon", 
    "_ReceivedCriticalHitRibbon", 
    "_ReceivedDamageByUnknownSourceRibbon", 
    "_ReceivedDamageHitRibbon", 
    "_ReceivedFireDamageZoneRibbon", 
    "_ReceivedFireHitRibbon", 
    "_ReceivedHERocketDamageRibbon", 
    "_ReceivedRamHitRibbon", 
    "_ReceivedWorldCollisionHitRibbon", 
    "_Ribbon", 
    "_RibbonClassFactory", 
    "_RibbonSingleClassFactory", 
    "_RibbonsCache", 
    "_RoleRibbon", 
    "_SingleVehicleDamageRibbon", 
    "_SingleVehicleReceivedHitRibbon", 
    "_SingleVehicleRibbon", 
    "_SpawnedBotCausedDamageRibbon", 
    "_StaticDeathZoneRibbon", 
    "_StunAssistRibbon", 
    "_TrackAssistRibbon", 
    "_WeatherZoneRibbon", 
    "_WorldCollisionHitRibbon", 
    "_createRibbonFromPlayerFeedbackEvent", 
    "_isRoleBonus", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "createRibbonsAggregator", 
    "defaultdict", 
    "dependency", 
    "logging", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BOMBERS", 
    "DEATH_ZONE", 
    "DROWNING", 
    "FIRE", 
    "OVERTURN", 
    "RAM", 
    "RECOVERY", 
    "SHOT", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.BATTLE_EFFICIENCY_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ARMOR", 
    "ASSIST", 
    "ASSIST_BY_ABILITY", 
    "ASSIST_SPOT", 
    "ASSIST_STUN", 
    "ASSIST_TRACK", 
    "BASE_CAPTURE_BLOCKED", 
    "BERSERKER", 
    "BURN", 
    "CAPTURE", 
    "COMMANDER_COORDINATION", 
    "COMMANDER_EAGLE_EYE", 
    "COMMANDER_EMERGENCY", 
    "COMMANDER_HOLD_LINE", 
    "COMMANDER_STAY_SHARP", 
    "COMMANDER_TUTOR", 
    "CRITS", 
    "DAMAGE", 
    "DAMAGE_BY_AIRSTRIKE", 
    "DAMAGE_BY_ARTILLERY", 
    "DAMAGE_BY_BATTLESHIP", 
    "DAMAGE_BY_DESTROYER", 
    "DAMAGE_BY_MINEFIELD", 
    "DEALT_DMG_BY_CLING_BRANDER", 
    "DEALT_DMG_BY_CORRODING_SHOT", 
    "DEALT_DMG_BY_FIRE_CIRCLE", 
    "DEALT_DMG_BY_THUNDER_STRIKE", 
    "DEATH_ZONE", 
    "DEFENCE", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DESTRUCTION", 
    "DETECTION", 
    "DRIVER_BULLETPROOF", 
    "DRIVER_MOTOR_EXPERT", 
    "DRIVER_SUSPENSION_REPAIR", 
    "ENEMY_SECTOR_CAPTURED", 
    "FIRE_DAMAGE_ZONE", 
    "GUNNER_FOCUS", 
    "GUNNER_LONE_WOLF", 
    "HE_ROCKET", 
    "LOADER_DESPERADO", 
    "LOADER_INTUITION", 
    "LOADER_MELEE", 
    "LOADER_SECOND_CHANCE", 
    "MINEFIELD_ZONE", 
    "PERK", 
    "RADIOMAN_EXPERT", 
    "RADIOMAN_SIDE_BY_SIDE", 
    "RADIOMAN_THREAT_SEARCH", 
    "RAM", 
    "RECEIVED_BURN", 
    "RECEIVED_BY_AIRSTRIKE", 
    "RECEIVED_BY_ARTILLERY", 
    "RECEIVED_BY_CLING_BRANDER", 
    "RECEIVED_BY_CORRODING_SHOT", 
    "RECEIVED_BY_DEATH_ZONE", 
    "RECEIVED_BY_FIRE_CIRCLE", 
    "RECEIVED_BY_MINEFIELD", 
    "RECEIVED_BY_SMOKE", 
    "RECEIVED_BY_THUNDER_STRIKE", 
    "RECEIVED_CRITS", 
    "RECEIVED_DAMAGE", 
    "RECEIVED_DMG_BY_SPAWNED_BOT", 
    "RECEIVED_HE_ROCKET", 
    "RECEIVED_RAM", 
    "RECEIVED_WORLD_COLLISION", 
    "SPAWNED_BOT_DMG", 
    "STATIC_DEATH_ZONE", 
    "STUN", 
    "TEAM_DESTRUCTION", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_RECOVERY", 
    "WEATHER_ZONE", 
    "WORLD_COLLISION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARTILLERY", 
    "BOMBERS", 
    "HIDE", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AIRSTRIKE", 
    "ARTILLERY", 
    "AT_SPG", 
    "AT_SPG_ELITE", 
    "BOSS", 
    "BUNKER", 
    "DAMAGE_SOURCES", 
    "FORT_ARTILLERY", 
    "HEAVY_TANK", 
    "HEAVY_TANK_ELITE", 
    "LIGHT_TANK", 
    "LIGHT_TANK_ELITE", 
    "MEDIUM_TANK", 
    "MEDIUM_TANK_ELITE", 
    "SPG", 
    "SPG_ELITE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.ROLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATSPG_ASSAULT", 
    "ATSPG_SNIPER", 
    "ATSPG_SUPPORT", 
    "ATSPG_UNIVERSAL", 
    "HT_ASSAULT", 
    "HT_BREAK", 
    "HT_SUPPORT", 
    "HT_UNIVERSAL", 
    "LT_SCOUT", 
    "LT_SUPPORT", 
    "LT_UNIVERSAL", 
    "MT_ASSAULT", 
    "MT_SNIPER", 
    "MT_SUPPORT", 
    "MT_UNIVERSAL", 
    "NOT_DEFINED", 
    "SPG"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FEEDBACK_EVENTS_TO_IGNORE", 
    "FEEDBACK_EVENT_TO_RIBBON_CLS_FACTORY", 
    "KILL_RIBBON_BATTLE_EFFICIENCY_TYPE", 
    "RIBBON_TYPES_AGGREGATED_WITH_KILL_RIBBON", 
    "_RibbonsAggregator__filterRibbons", 
    "_RibbonsAggregator__getSortedList", 
    "_RibbonsAggregator__onRespawnBaseMoving", 
    "_aggregateRibbons", 
    "_onPerksChanged", 
    "_onPlayerFeedbackReceived", 
    "_onPostMortemSwitched", 
    "_onVehicleStateUpdated", 
    "clearRibbonsData", 
    "getRibbon", 
    "resetRibbonData", 
    "resume", 
    "sessionProvider", 
    "start", 
    "stop", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPerksChanged

- Kind: method
- Signature: (self, perkData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "perkData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.clearRibbonsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.getRibbon

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resetRibbonData

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregateRibbons", 
    "_onPlayerFeedbackReceived"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._aggregateRibbons

- Kind: method
- Signature: (self, ribbons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbons"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._onPlayerFeedbackReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDamageSource", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_AssistRibbonClassFactory__radioAssistCls", 
    "_AssistRibbonClassFactory__stunAssistCls", 
    "_AssistRibbonClassFactory__trackAssistCls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ALL", 
    "BASE_CAPTURE_BLOCKED", 
    "BASE_CAPTURE_DROPPED", 
    "BASE_CAPTURE_POINTS", 
    "CRIT", 
    "CRITS_EVENTS", 
    "DAMAGE", 
    "DAMAGE_EVENTS", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "DETECTED", 
    "DISCLOSED_ATTACK_REASON_IDS", 
    "ENEMY_SECTOR_CAPTURED", 
    "EQUIPMENT_EVENTS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_IF_TARGET_INVISIBLE", 
    "INSPIRE_ASSIST", 
    "KILL", 
    "LS_GAMEPLAY_ACTION", 
    "MULTI_STUN", 
    "POINTS_EVENTS", 
    "RADIO_ASSIST", 
    "RECEIVED_CRIT", 
    "RECEIVED_DAMAGE", 
    "SMOKE_ASSIST", 
    "SPOTTED", 
    "STUN_ASSIST", 
    "STUN_EVENTS", 
    "TANKING", 
    "TARGET_EVENTS", 
    "TARGET_POINTS_EVENTS", 
    "TARGET_VISIBILITY", 
    "TRACK_ASSIST", 
    "VEHICLE_HEALTH_ADDED", 
    "VISIBILITY_EVENTS", 
    "packCrits", 
    "packDamage", 
    "packVisibility", 
    "unpackAttackReason", 
    "unpackCrits", 
    "unpackDamage", 
    "unpackEntityDamage", 
    "unpackVisibility"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "critsCount", 
      "attackReasonID", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "127", 
      "False", 
      "16", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "damage", 
      "attackReasonID", 
      "isBurst", 
      "shellTypeID", 
      "shellIsGold", 
      "secondaryAttackReasonID", 
      "isRoleAction", 
      "isAutoShoot", 
      "attackReasonExtID", 
      "attackerMechanicShotMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "127", 
      "False", 
      "16", 
      "False", 
      "False", 
      "-1", 
      "0"
    ], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "isVisible", 
      "isDirect", 
      "isRoleAction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedCrits"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedDamage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedVisibility"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_canAggregate", 
    "_sessionID", 
    "createFromFeedbackEvent", 
    "getSessionID", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getSessionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_aggregate", 
    "_points", 
    "createFromFeedbackEvent", 
    "getPoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDamageSource", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_DamageRibbonClassFactory__artDmgCls", 
    "_DamageRibbonClassFactory__artFireCls", 
    "_DamageRibbonClassFactory__berserker", 
    "_DamageRibbonClassFactory__bombDmgCls", 
    "_DamageRibbonClassFactory__bombFireCls", 
    "_DamageRibbonClassFactory__damageByAirStrike", 
    "_DamageRibbonClassFactory__damageByArtillery", 
    "_DamageRibbonClassFactory__damageByMinefield", 
    "_DamageRibbonClassFactory__damageByThunderStrike", 
    "_DamageRibbonClassFactory__damageCls", 
    "_DamageRibbonClassFactory__damagedByBattleshipCls", 
    "_DamageRibbonClassFactory__damagedByCorrodingShot", 
    "_DamageRibbonClassFactory__damagedByDestroyerCls", 
    "_DamageRibbonClassFactory__damagedByFortArtillery", 
    "_DamageRibbonClassFactory__damagedBySmoke", 
    "_DamageRibbonClassFactory__deathZoneCls", 
    "_DamageRibbonClassFactory__dmgByClingBrander", 
    "_DamageRibbonClassFactory__dmgByFireCircle", 
    "_DamageRibbonClassFactory__fireCls", 
    "_DamageRibbonClassFactory__fireDamageZoneCls", 
    "_DamageRibbonClassFactory__heRocketDamageCls", 
    "_DamageRibbonClassFactory__minefieldZoneCls", 
    "_DamageRibbonClassFactory__ramCls", 
    "_DamageRibbonClassFactory__recoveryCls", 
    "_DamageRibbonClassFactory__spawnedBotDmgCls", 
    "_DamageRibbonClassFactory__staticDeathZoneCls", 
    "_DamageRibbonClassFactory__wcCls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 910, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_extractTargetsAmount", 
    "createFromFeedbackEvent", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon._extractTargetsAmount

- Kind: method
- Signature: (cls, extraValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "extraValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_extractExtraValue", 
    "_extractTargetsAmount", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractExtraValue

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractTargetsAmount

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue", 
    "createFromFeedbackEvent", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createFromFeedbackEvent", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1081, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createFromFeedbackEvent", 
    "getExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1070, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_damagePoints", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicDestructibleDestroyed__extraValue", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicDestructiblesDefended__extraValue", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EpicRecoveryRibbon__extraValue", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1017, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getDamageSource"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_extractExtraValue", 
    "_extractTargetsAmount", 
    "_targetsAmount", 
    "getTargetsAmount"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractTargetsAmount

- Kind: method
- Signature: (cls, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon.getTargetsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_vehicles", 
    "createFromFeedbackEvent", 
    "getExtraValue", 
    "getTotalExtraValue", 
    "getVehIDs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getExtraValue

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getTotalExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getVehIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PerkRibbon__perkID", 
    "_canAggregate", 
    "createFromFeedbackEvent", 
    "getPerkID", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getPerkID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_extractExtraValue", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ReceivedDamageByUnknownSourceRibbon__extraValue", 
    "createFromFeedbackEvent", 
    "getDamageSource", 
    "getExtraValue", 
    "setExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.setExtraValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDamageSource", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 496, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_id", 
    "_isAggregating", 
    "aggregate", 
    "createFromFeedbackEvent", 
    "getFormatter", 
    "getID", 
    "getType", 
    "isAggregating", 
    "isRoleBonus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getFormatter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isAggregating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isRoleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getRibbonClass"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_RibbonSingleClassFactory__cls", 
    "getRibbonClass"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RibbonsCache__ribbons", 
    "_RibbonsCache__typeToIDs", 
    "add", 
    "clear", 
    "get", 
    "iterByType", 
    "pop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.add

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.get

- Kind: method
- Signature: (self, ribbonID, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ribbonID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.iterByType

- Kind: method
- Signature: (self, ribbonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonType"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.pop

- Kind: method
- Signature: (self, ribbonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isRoleBonus", 
    "_role", 
    "createFromFeedbackEvent", 
    "isRoleBonus", 
    "role"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.isRoleBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.role

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_canAggregate", 
    "_extractExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_aggregate", 
    "_canAggregate", 
    "_extraValue", 
    "_extractExtraValue", 
    "_targetVehID", 
    "createFromFeedbackEvent", 
    "getDamageSource", 
    "getExtraValue", 
    "getVehicleID", 
    "setExtraValue"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._extractExtraValue

- Kind: method
- Signature: (cls, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getDamageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getExtraValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.setExtraValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_aggregate", 
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WeatherZoneRibbon__weatherZoneID", 
    "_aggregate", 
    "_canAggregate", 
    "createFromFeedbackEvent", 
    "getType", 
    "getWeatherZoneID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._aggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._canAggregate

- Kind: method
- Signature: (self, ribbon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ribbon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.createFromFeedbackEvent

- Kind: method
- Signature: (cls, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getWeatherZoneID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._createRibbonFromPlayerFeedbackEvent

- Kind: function
- Signature: (aggregator, ribbonID, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "aggregator", 
      "ribbonID", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._isRoleBonus

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._logger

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

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.createRibbonsAggregator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/ribbons_aggregator.py", 
    "first_line": 1625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.BATTLE_EFFICIENCY_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.DAMAGE_SOURCE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._aggregateRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer._onPlayerFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregatorPlayer — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__filterRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__getSortedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._RibbonsAggregator__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._aggregateRibbons (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPerksChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPlayerFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.clearRibbonsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.getRibbon (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resetRibbonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.resume (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator.suspend (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.RibbonsAggregator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AirStrikeDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryCriticalHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryFireHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedDamageHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ArtilleryReceivedFireHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._AssistRibbonClassFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.packVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackAttackReason (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackCrits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackEntityDamage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BET.unpackVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureBlocked — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getSessionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseCaptureRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BaseDefenceRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon.getPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BasePointsRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BattleshipRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BlockedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersFireHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedCriticalHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedDamageHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._BombersReceivedFireHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CausedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalRibbonClassFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DamageRibbonClassFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByClingBrander — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByCorrodingShot — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByFireCircle — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DealtDamageByThunderStrike — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._DeathZoneRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon._extractTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemiesStunRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon._extractTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyDetectionRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EnemyKillRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicAbilityAssist — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDefenderBonus — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDamaged — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructibleDestroyed — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicDestructiblesDefended — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicEnemySectorCapturedRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicRecoveryRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._EpicBaseRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FireHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedCriticalHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._FortArtilleryReceivedDamageHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._HERocketDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MinefieldZoneRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon._extractTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon.getTargetsAmount (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getTotalExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon.getVehIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiVehicleRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._MultiTargetsRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getPerkID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._PerkRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RadioAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RamHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBerserkerHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByAirStrikeRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByArtilleryRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByClingBranderRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingCorrodingShotRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingSmokeRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByDamagingThunderStrikeRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByFireCircleRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByHealthAddedRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedByMinefieldRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedBySpawnedBotHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedCriticalHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._CriticalHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon.setExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireDamageZoneRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedFireHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedHERocketDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedRamHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedWorldCollisionHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory.getRibbonClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonSingleClassFactory — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonClassFactory (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.iterByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache.pop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RibbonsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isRoleBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon.isAggregating (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.isRoleBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon.role (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleReceivedHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon._extractExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getDamageSource (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.getVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon.setExtraValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._RoleRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SpawnedBotCausedDamageRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StaticDeathZoneRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._ReceivedDamageByUnknownSourceRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._StunAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._TrackAssistRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._aggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon._canAggregate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.createFromFeedbackEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon.getWeatherZoneID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WeatherZoneRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._Ribbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._WorldCollisionHitRibbon — INHERITS → gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator._SingleVehicleDamageRibbon (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator — IMPORTS → Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.ribbons_aggregator — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:23Z | runtime_introspection | Read-only REPL inventory: 331 symbols and 328 relationships.
