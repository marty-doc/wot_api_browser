# battle_royale.gui.battle_control.controllers.br_battle_sounds runtime API

- Module: battle_royale.gui.battle_control.controllers.br_battle_sounds
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:59Z
- Symbols: 301
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.controllers.br_battle_sounds

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "ATTACK_REASON", 
    "AirDropEvent", 
    "AirDropSoundPlayer", 
    "ArenaPeriodSoundPlayer", 
    "ArenaTypeSoundPlayer", 
    "BATTLE_EVENT_TYPE", 
    "BRBattleSoundController", 
    "BREventParams", 
    "BREvents", 
    "BRStates", 
    "BaseEfficiencySoundPlayer", 
    "BattleReplay", 
    "BattleRoyaleComponents", 
    "BattleRoyaleEquipments", 
    "BerserkerSoundPlayer", 
    "BigWorld", 
    "BomberHitSoundPlayer", 
    "COUNTDOWN_STATE", 
    "CallbackDelayer", 
    "ClingBranderSoundPlayer", 
    "DIRECT_DETECTION_TYPE", 
    "DeathScreenSoundPlayer", 
    "DeathzoneSoundPlayer", 
    "EQUIPMENT_STAGES", 
    "EVENT_BUS_SCOPE", 
    "EnemiesAmountSoundPlayer", 
    "EquipmentComponentSoundPlayer", 
    "EquipmentSoundPlayer", 
    "FEEDBACK_EVENT_ID", 
    "GUI_ITEM_TYPE", 
    "IAbstractPeriodView", 
    "IBattleSessionProvider", 
    "IProgressionListener", 
    "IRadarListener", 
    "ISpawnListener", 
    "IVehicleCountListener", 
    "IViewComponentsCtrlListener", 
    "InstallModuleSoundPlayer", 
    "KamikazeSoundPlayer", 
    "LevelSoundPlayer", 
    "LootAction", 
    "LootSoundPlayer", 
    "Matrix", 
    "MineFieldSoundPlayer", 
    "ONE_MINUTE", 
    "PERSONAL_EFFICIENCY_TYPE", 
    "PLAYER_GUI_PROPS", 
    "PhaseSoundPlayer", 
    "PostmortemSoundPlayer", 
    "RadarSoundPlayer", 
    "RevivalSoundPlayer", 
    "SelectRespawnSoundPlayer", 
    "ShotPassionSoundPlayer", 
    "SoundGroups", 
    "SoundPlayersController", 
    "StatusSoundPlayer", 
    "TIMER_VIEW_STATE", 
    "TankSoundObjectsIndexes", 
    "VEHICLE_VIEW_STATE", 
    "VehicleSpottedStatus", 
    "VehicleStateSoundPlayer", 
    "WWISE", 
    "_DamagingSmokeAreaSoundPlayer", 
    "_HealingRepairSoundPlayer", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "g_eventBus", 
    "g_playerEvents", 
    "getBattleRoyaleSettings", 
    "getEquipmentById", 
    "getSmokeDataByPredicate", 
    "isItemVehicleHull", 
    "isSpawnedBot", 
    "logging", 
    "vehicles", 
    "vos_collections"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ABILITY_ASSIST_BLIZZARD", 
    "ABILITY_ASSIST_BUFF", 
    "ABILITY_ASSIST_SONAR", 
    "ADAPTATION_HEALTH_RESTORE", 
    "ARTILLERY_EQ", 
    "ARTILLERY_PROTECTION", 
    "ARTILLERY_SECTOR", 
    "BASE_DEFENDER_BONUS", 
    "BATTLESHIP", 
    "BERSERKER", 
    "BLIZZARD_ABILITY", 
    "BOMBERS", 
    "BOMBER_EQ", 
    "BRANDER_RAM", 
    "BUNKER_DESTROYED", 
    "CGF_WORLD", 
    "CLING_BRANDER", 
    "CLING_BRANDER_RAM", 
    "CORRODING_SHOT", 
    "DAMAGE_ZONE", 
    "DART", 
    "DEATH_ZONE", 
    "DESTROYER", 
    "DROWNING", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FORT_ARTILLERY_EQ", 
    "GAS_ATTACK", 
    "HE_ROCKET", 
    "LS_ABILITY_AOE_DAMAGE", 
    "LS_ABILITY_IGNITE", 
    "LS_ABILITY_VAMPIRE", 
    "LS_BOMBER_EXPLOSION", 
    "LS_DEATH_PIT", 
    "LS_EXTRA_DAMAGE_SITUATIONAL", 
    "LS_LEAVER", 
    "LS_OBELISK_DAMAGE_TRANSFER", 
    "LS_PASSIVE_IGNITE", 
    "LS_PASSIVE_VAMPIRE", 
    "LS_PHASE_TIMER", 
    "LS_SHOT_AOE_DAMAGE", 
    "LS_SHOT_AOE_DRAIN_ENEMY_HP", 
    "LS_SHOT_AOE_STUN", 
    "MANUAL", 
    "MINEFIELD_EQ", 
    "MINEFIELD_ZONE", 
    "MISSILE_DAMAGE", 
    "NONE", 
    "OVERHEAT_EXECUTE", 
    "OVERTURN", 
    "RAGE", 
    "RAM", 
    "RECOVERY", 
    "REDIRECTED_DAMAGE", 
    "SHOT", 
    "SLAVE_BOT_DAMAGED", 
    "SMOKE", 
    "SNOWSTORM", 
    "SONAR_ABILITY", 
    "SPAWNED_BOT_EXPLOSION", 
    "STATIC_DEATH_ZONE", 
    "THUNDER_STRIKE", 
    "ULTIMATE", 
    "VEHICLE_EXPLOSION", 
    "WORLD_COLLISION", 
    "getIndex", 
    "getValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "attackReason"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIR_DROP_ENTERED", 
    "AIR_DROP_LANDED", 
    "AIR_DROP_LEFT", 
    "AIR_DROP_NXT_SPAWNED", 
    "AIR_DROP_SPAWNED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_AirDropSoundPlayer__onAirDropSpawned", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer._AirDropSoundPlayer__onAirDropSpawned

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ArenaPeriodSoundPlayer__checkBattleEnd", 
    "_ArenaPeriodSoundPlayer__sessionProvider", 
    "detachedFromCtrl", 
    "setAdditionalInfo", 
    "setLives", 
    "setPeriod", 
    "setPlayerVehicleAlive"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener", 
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer._ArenaPeriodSoundPlayer__checkBattleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 706, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setLives

- Kind: method
- Signature: (self, lives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lives"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPlayerVehicleAlive

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BRBattleSoundController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SHOT_PASSION_MULTIPLIER", 
    "setEventParam"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams.setEventParam

- Kind: method
- Signature: (paramName, paramValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "paramName", 
      "paramValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.getSoundObject

- Kind: method
- Signature: (name, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSound

- Kind: method
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSoundPos

- Kind: method
- Signature: (eventName, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "STATE_BR", 
    "STATE_BR_OFF", 
    "STATE_BR_ON", 
    "STATE_DEATHZONE", 
    "STATE_DEATHZONE_IN", 
    "STATE_DEATHZONE_OUT", 
    "STATE_PHASE", 
    "STATE_PHASE_FINAL", 
    "STATE_PHASE_MIDDLE", 
    "STATE_PHASE_START", 
    "STATE_POSTMORTEM", 
    "STATE_POSTMORTEM_OFF", 
    "STATE_POSTMORTEM_ON", 
    "STATE_STATUS", 
    "STATE_STATUS_COMBAT", 
    "STATE_STATUS_EXPLORING", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates.setState

- Kind: method
- Signature: (stateName, stateValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "stateName", 
      "stateValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._onEfficiencyReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleComponents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FIRE_CIRCLE", 
    "SHOT_PASSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BerserkerSoundPlayer__stopEffect", 
    "_BerserkerSoundPlayer__updateEffect", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__stopEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__updateEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BomberHitSoundPlayer__DAMAGE_TYPE", 
    "_onEfficiencyReceived"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer._onEfficiencyReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.COUNTDOWN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "START", 
    "STOP", 
    "UNDEFINED", 
    "VISIBLE", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ClingBranderSoundPlayer__CLING_BRANDER_VEH_NAME", 
    "_ClingBranderSoundPlayer__onVehicleKilled", 
    "_ClingBranderSoundPlayer__sessionProvider", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer._ClingBranderSoundPlayer__onVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DIRECT_DETECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DeathScreenSoundPlayer__onShowDeathScreen", 
    "_DeathScreenSoundPlayer__sessionProvider", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer._DeathScreenSoundPlayer__onShowDeathScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DeathzoneSoundPlayer__stopEvent", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._DeathzoneSoundPlayer__stopEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 2057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EnemiesAmountSoundPlayer__sessionProvider", 
    "setFrags", 
    "setVehicles"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setFrags

- Kind: method
- Signature: (self, frags, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "frags", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setVehicles

- Kind: method
- Signature: (self, count, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "count", 
      "_", 
      "__"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getComponentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getEquipmentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated

- Kind: method
- Signature: (self, equipmentName, vehicleID, equipmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "equipmentName", 
      "vehicleID", 
      "equipmentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._stopSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EquipmentSoundPlayer__onEquipmentUpdated", 
    "_EquipmentSoundPlayer__sessionProvider", 
    "detachedFromCtrl", 
    "setPlayerVehicleAlive"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.setPlayerVehicleAlive

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.FEEDBACK_EVENT_ID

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider", 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MAX_PERCENT_AMOUNT", 
    "onMaxLvlAchieved", 
    "selectVehicleModule", 
    "setAverageBattleLevel", 
    "setUpgradeDisabled", 
    "setUpgradeEnabled", 
    "setVehicleChangeResponse", 
    "setVehicleChanged", 
    "setVehicleVisualChangingFinished", 
    "setVehicleVisualChangingStarted", 
    "updateData", 
    "vehicleChangeRequestSent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.onMaxLvlAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.selectVehicleModule

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setAverageBattleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeDisabled

- Kind: method
- Signature: (self, cooldownTime, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cooldownTime", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChangeResponse

- Kind: method
- Signature: (self, intCD, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChanged

- Kind: method
- Signature: (self, vehicle, newModuleIntCD, vehicleRecreated)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "newModuleIntCD", 
      "vehicleRecreated"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingFinished

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingStarted

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.updateData

- Kind: method
- Signature: (self, arenaLevelData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaLevelData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.vehicleChangeRequestSent

- Kind: method
- Signature: (self, intCD, successfullySent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "successfullySent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/progression_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "radarActivated", 
    "radarActivationFailed", 
    "radarInfoReceived", 
    "radarIsReady", 
    "reset", 
    "startTimeOut", 
    "timeOutDone"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivated

- Kind: method
- Signature: (self, radarRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarRadius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivationFailed

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarInfoReceived

- Kind: method
- Signature: (self, radarInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarIsReady

- Kind: method
- Signature: (self, isReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReady"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.startTimeOut

- Kind: method
- Signature: (self, timeLeft, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.timeOutDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/radar_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "closeSpawnPoints", 
    "componentChanged", 
    "onSelectPoint", 
    "setSpawnPoints", 
    "showSpawnPoints", 
    "updateBlockToResurrectTime", 
    "updateCloseTime", 
    "updateLives", 
    "updatePoint", 
    "updateRespawnTime", 
    "updateTeammateRespawnTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.closeSpawnPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.componentChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.onSelectPoint

- Kind: method
- Signature: (self, pointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.setSpawnPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.showSpawnPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateBlockToResurrectTime

- Kind: method
- Signature: (self, blockTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blockTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateCloseTime

- Kind: method
- Signature: (self, timeLeft, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "timeLeft", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateLives

- Kind: method
- Signature: (self, livesLeft, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "livesLeft", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updatePoint

- Kind: method
- Signature: (self, vehicleId, pointId, prevPointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "pointId", 
      "prevPointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateRespawnTime

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateTeammateRespawnTime

- Kind: method
- Signature: (self, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/spawn_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "setFrags", 
    "setLives", 
    "setPlayerVehicleAlive", 
    "setTotalCount", 
    "setVehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setFrags

- Kind: method
- Signature: (self, frags, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "frags", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/vehicles_count_ctrl.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setLives

- Kind: method
- Signature: (self, lives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lives"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/vehicles_count_ctrl.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setPlayerVehicleAlive

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/vehicles_count_ctrl.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setTotalCount

- Kind: method
- Signature: (self, vehicles, teams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "teams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/vehicles_count_ctrl.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setVehicles

- Kind: method
- Signature: (self, count, vehicles, teamsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "count", 
      "vehicles", 
      "teamsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/vehicles_count_ctrl.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "detachedFromCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/view_components.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_InstallModuleSoundPlayer__PLAYER_MIDDLE_LEVEL", 
    "_InstallModuleSoundPlayer__sessionProvider", 
    "setVehicleChangeResponse"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer.setVehicleChangeResponse

- Kind: method
- Signature: (self, intCD, success)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "success"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_KamikazeSoundPlayer__KAMIKAZE_VEH_NAME", 
    "_KamikazeSoundPlayer__onVehicleEnterWorld", 
    "_KamikazeSoundPlayer__onVehicleKilled", 
    "_KamikazeSoundPlayer__sessionProvider", 
    "destroy", 
    "init", 
    "updateVehiclesStats"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleEnterWorld

- Kind: method
- Signature: (self, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.updateVehiclesStats

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_LevelSoundPlayer__sessionProvider", 
    "updateData"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer.updateData

- Kind: method
- Signature: (self, arenaLevelData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaLevelData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PICKUP_FAILED", 
    "PICKUP_STARTED", 
    "PICKUP_SUCCEEDED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onEfficiencyReceived"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer._onEfficiencyReceived

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PERSONAL_EFFICIENCY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ASSIST_DAMAGE", 
    "BLOCKED_DAMAGE", 
    "DAMAGE", 
    "RECEIVED_CRITICAL_HITS", 
    "RECEIVED_DAMAGE", 
    "STUN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PhaseSoundPlayer__averageLevel", 
    "_PhaseSoundPlayer__currentState", 
    "_PhaseSoundPlayer__enemyTeamsCount", 
    "_PhaseSoundPlayer__finalPhaseEnemiesCount", 
    "_PhaseSoundPlayer__middlePhaseAverageLevel", 
    "_PhaseSoundPlayer__setSoundState", 
    "_PhaseSoundPlayer__updatePhase", 
    "setAverageBattleLevel", 
    "setVehicles"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener", 
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__setSoundState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__updatePhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setAverageBattleLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setVehicles

- Kind: method
- Signature: (self, _, __, teamsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "__", 
      "teamsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setPlayerVehicleAlive"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer.setPlayerVehicleAlive

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "radarInfoReceived"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer.radarInfoReceived

- Kind: method
- Signature: (self, radarInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radarInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_RevivalSoundPlayer__REVIVAL_IMPOSSIBLE_LIVES_AMOUNT", 
    "_RevivalSoundPlayer__getAlly", 
    "_RevivalSoundPlayer__getTimeGoneFromStart", 
    "_RevivalSoundPlayer__isRevivalPossible", 
    "_RevivalSoundPlayer__isSquad", 
    "_RevivalSoundPlayer__isSummonedVehicle", 
    "_RevivalSoundPlayer__onLivesChanged", 
    "_RevivalSoundPlayer__onPeriodChange", 
    "_RevivalSoundPlayer__onPlayerVehicleAliveChanged", 
    "_RevivalSoundPlayer__onVehicleKilled", 
    "_RevivalSoundPlayer__revivalExpiresSoon", 
    "_RevivalSoundPlayer__revivalImpossible", 
    "_RevivalSoundPlayer__sessionProvider", 
    "_subscribe", 
    "_unsubscribe", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getTimeGoneFromStart

- Kind: method
- Signature: (endTime, length)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "endTime", 
      "length"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isRevivalPossible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSummonedVehicle

- Kind: method
- Signature: (veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "veh"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onLivesChanged

- Kind: method
- Signature: (self, lives)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lives"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPeriodChange

- Kind: method
- Signature: (self, period, endTime, length, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "period", 
      "endTime", 
      "length", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPlayerVehicleAliveChanged

- Kind: method
- Signature: (self, isAlive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalExpiresSoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalImpossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SelectRespawnSoundPlayer__selectEndingSoonTime", 
    "onSelectPoint", 
    "setCountdown", 
    "updatePoint"
  ], 
  "bases": [
    "battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.onSelectPoint

- Kind: method
- Signature: (self, pointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.updatePoint

- Kind: method
- Signature: (self, vehicleId, pointId, prevPointId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "pointId", 
      "prevPointId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ShotPassionSoundPlayer__isActive", 
    "_ShotPassionSoundPlayer__sessionProvider", 
    "_getComponentName", 
    "_getEquipmentName", 
    "_onEquipmentComponentUpdated", 
    "_stopSounds", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getComponentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getEquipmentName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, equipmentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vehicleID", 
      "equipmentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._stopSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_StatusSoundPlayer__ON_OBSERVED_DURATION", 
    "_StatusSoundPlayer__onObservationDone", 
    "_StatusSoundPlayer__onObservedByEnemy", 
    "_StatusSoundPlayer__onVehicleEnterWorld", 
    "_StatusSoundPlayer__onVehicleFeedbackReceived", 
    "_StatusSoundPlayer__onVehicleLeaveWorld", 
    "_StatusSoundPlayer__updateStatus", 
    "destroy", 
    "init"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservationDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservedByEnemy

- Kind: method
- Signature: (self, detectionType, isObserved)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "detectionType", 
      "isObserved"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleEnterWorld

- Kind: method
- Signature: (self, vProxy, vInfo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vProxy", 
      "vInfo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__updateStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.TankSoundObjectsIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CHASSIS", 
    "COUNT", 
    "ENGINE", 
    "GUN", 
    "HIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VEHICLE_VIEW_STATE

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleSpottedStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEFAULT", 
    "SPOTTED", 
    "UNSPOTTED"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/sound_ctrls/common.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DamagingSmokeAreaSoundPlayer__isEquipmentWithDamage", 
    "_DamagingSmokeAreaSoundPlayer__stopEvent", 
    "_onSwitchViewPoint", 
    "_onVehicleStateUpdated", 
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__isEquipmentWithDamage

- Kind: method
- Signature: (self, equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipmentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__stopEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onSwitchViewPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 984, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_onVehicleStateUpdated"
  ], 
  "bases": [
    "gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer"
  ]
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/controllers/br_battle_sounds.py", 
    "first_line": 951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds._logger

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

### battle_royale.gui.battle_control.controllers.br_battle_sounds.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.getBattleRoyaleSettings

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
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.getEquipmentById

- Kind: function
- Signature: (equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipmentId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/battle_royale/br_helpers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.getSmokeDataByPredicate

- Kind: function
- Signature: (smokeInfo, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "smokeInfo", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/battle_royale/br_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.isItemVehicleHull

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.battle_control.controllers.br_battle_sounds.isSpawnedBot

- Kind: function
- Signature: (vehicleTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleTags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/battle_royale.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getIndex (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON.getValue (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer._AirDropSoundPlayer__onAirDropSpawned (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.AirDropSoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer._ArenaPeriodSoundPlayer__checkBattleEnd (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setAdditionalInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPeriod (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaPeriodSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ArenaTypeSoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BRBattleSoundController — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayersController (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams.setEventParam (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREventParams — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.getSoundObject (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSound (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents.playSoundPos (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BREvents — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates.setState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BRStates — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer._unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BaseEfficiencySoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleComponents — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__stopEffect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._BerserkerSoundPlayer__updateEffect (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BerserkerSoundPlayer — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.BomberHitSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.COUNTDOWN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.delayCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer.stopCallback (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer._ClingBranderSoundPlayer__onVehicleKilled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ClingBranderSoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer._DeathScreenSoundPlayer__onShowDeathScreen (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathScreenSoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._DeathzoneSoundPlayer__stopEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.DeathzoneSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EQUIPMENT_STAGES.toString (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setFrags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EnemiesAmountSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._EquipmentComponentSoundPlayer__onVehicleControlling (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getComponentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._getEquipmentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer._stopSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentComponentSoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer._EquipmentSoundPlayer__onEquipmentUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.detachedFromCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.EquipmentSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.onMaxLvlAchieved (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.selectVehicleModule (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeDisabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setUpgradeEnabled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChangeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingFinished (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.setVehicleVisualChangingStarted (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener.vehicleChangeRequestSent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IProgressionListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarActivationFailed (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.radarIsReady (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.reset (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.startTimeOut (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener.timeOutDone (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IRadarListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.closeSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.componentChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.onSelectPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.setSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.showSpawnPoints (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateBlockToResurrectTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateCloseTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updatePoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener.updateTeammateRespawnTime (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ISpawnListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setFrags (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setLives (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setTotalCount (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IVehicleCountListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener.detachedFromCtrl (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.IViewComponentsCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer.setVehicleChangeResponse (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.InstallModuleSoundPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer._KamikazeSoundPlayer__onVehicleKilled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer.updateVehiclesStats (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.KamikazeSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer.updateData (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LevelSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootAction — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.LootSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToAxis (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyToOrigin (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyV4Point (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.applyVector (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.get (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.getElement (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invert (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.invertOrthonormal (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.lookAt (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.orthogonalProjection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.perspectiveProjection (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.postMultiply (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.preMultiply (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.set (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setElement (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setIdentity (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateX (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateY (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateYPR (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setRotateZ (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setScale (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setTranslate (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.setZero (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.determinant (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.isMirrored (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.pitch (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.roll (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.scale (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.translation (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix.yaw (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer._onEfficiencyReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.MineFieldSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.BaseEfficiencySoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PERSONAL_EFFICIENCY_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__setSoundState (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer._PhaseSoundPlayer__updatePhase (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setAverageBattleLevel (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer.setVehicles (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.progression_ctrl.IProgressionListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PhaseSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer.setPlayerVehicleAlive (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.PostmortemSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.vehicles_count_ctrl.IVehicleCountListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer.radarInfoReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RadarSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.radar_ctrl.IRadarListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getAlly (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__getTimeGoneFromStart (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSummonedVehicle (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onLivesChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPeriodChange (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onPlayerVehicleAliveChanged (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__onVehicleKilled (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalExpiresSoon (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__revivalImpossible (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isRevivalPossible (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — DECLARES_PROPERTY → battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer._RevivalSoundPlayer__isSquad (Runtime property descriptor)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.RevivalSoundPlayer — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.onSelectPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.setCountdown (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer.updatePoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer — INHERITS → battle_royale.gui.battle_control.controllers.spawn_ctrl.ISpawnListener (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SelectRespawnSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getComponentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._getEquipmentName (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer._stopSounds (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.ShotPassionSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.EquipmentComponentSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.SoundPlayersController — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservationDone (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onObservedByEnemy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleEnterWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleFeedbackReceived (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__onVehicleLeaveWorld (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer._StatusSoundPlayer__updateStatus (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer.init (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.StatusSoundPlayer — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.TankSoundObjectsIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleSpottedStatus — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._subscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer._unsubscribe (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds.VehicleStateSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.SoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__isEquipmentWithDamage (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._DamagingSmokeAreaSoundPlayer__stopEvent (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onSwitchViewPoint (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer.destroy (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._DamagingSmokeAreaSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer — DECLARES_METHOD → battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer._onVehicleStateUpdated (Runtime class dictionary)
- battle_royale.gui.battle_control.controllers.br_battle_sounds._HealingRepairSoundPlayer — INHERITS → gui.battle_control.controllers.sound_ctrls.common.VehicleStateSoundPlayer (Runtime class __bases__)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → BattleReplay (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → SoundGroups (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → WWISE (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → gui.battle_control.arena_info.vos_collections (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.gui.battle_control.controllers.br_battle_sounds — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:59Z | runtime_introspection | Read-only REPL inventory: 301 symbols and 305 relationships.
