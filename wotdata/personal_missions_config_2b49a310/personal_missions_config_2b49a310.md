# personal_missions_config runtime API

- Module: personal_missions_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:15Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### personal_missions_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ASSIST_TYPES", 
    "ATTACK_REASON", 
    "CONDITION_ICON", 
    "CRIT_TYPES", 
    "DESCRIPTIONS", 
    "DISPLAY_TYPE", 
    "MULTIPLIER_TYPE", 
    "PM2_VERSION", 
    "PROCESSOR_PARAMETERS", 
    "PROGRESS_TEMPLATE", 
    "TARGET_NATIONS", 
    "VEHICLE_CLASS", 
    "VISIBLE_SCOPE", 
    "_config", 
    "absolute_import", 
    "getQuestConfig"
  ]
}

### personal_missions_config.ASSIST_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "INSPIRE", 
    "RADIO", 
    "SMOKE", 
    "STUN", 
    "TRACK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### personal_missions_config.ATTACK_REASON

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

### personal_missions_config.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions_config.ATTACK_REASON", 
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

### personal_missions_config.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "personal_missions_config.ATTACK_REASON", 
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

### personal_missions_config.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### personal_missions_config.CRIT_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_MODULES", 
    "DESTROYED_INNER_MODULES_AND_TANKMAN", 
    "DESTROYED_TRACKS", 
    "INNER_MODULES_AND_TANKMEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### personal_missions_config.DESCRIPTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AVERAGE", 
    "HEADER", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### personal_missions_config.DISPLAY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

### personal_missions_config.MULTIPLIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ATTEMPTS", 
    "PROGRESS"
  ], 
  "bases": []
}

### personal_missions_config.PM2_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### personal_missions_config.PROCESSOR_PARAMETERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ASSIST_TYPES", 
    "ATTACKER_CLASSES", 
    "ATTACKER_DEALT_MORE_DAMAGE", 
    "ATTACKER_MOVING_SPEED_GREATER_OR_EQUAL", 
    "ATTACKER_STAY_ALIVE", 
    "ATTACKER_UNHARMED", 
    "ATTACKER_WAS_INVISIBLE", 
    "ATTACK_REASONS", 
    "CRIT_TYPES", 
    "DAMAGE_DEALT", 
    "DESIRED_POSITION", 
    "DIRECT_HITS_RECEIVED", 
    "DISTANCE_GREATER_OR_EQUAL", 
    "DISTANCE_IN_VISION_RADIUS", 
    "DISTANCE_SHORTER_OR_EQUAL", 
    "HITS", 
    "MARK_OF_MASTERY", 
    "MEDAL", 
    "SHOULD_BE_INVISIBLE", 
    "SHOULD_BE_UNSPOTTED", 
    "STUN_SEVERAL_TARGETS", 
    "TARGET_ALLIANCE", 
    "TARGET_CLASSES", 
    "TARGET_IMMOBILIZED", 
    "TARGET_IS_MOVING", 
    "TARGET_IS_NOT_SPOTTED", 
    "TARGET_IS_STATIONARY", 
    "TARGET_LEVEL_DIFF", 
    "TARGET_LEVEL_GREATER_OR_EQUAL", 
    "TARGET_NATIONS", 
    "UNIQUE_ATTACKER", 
    "UNIQUE_TARGET", 
    "VEHICLE_HEALTH_FACTOR"
  ], 
  "bases": []
}

### personal_missions_config.PROGRESS_TEMPLATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIATHLON", 
    "BINARY", 
    "COUNTER", 
    "VALUE"
  ], 
  "bases": []
}

### personal_missions_config.TARGET_NATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ANOTHER_ALLIANCE", 
    "SAME_ALLIANCE"
  ], 
  "bases": []
}

### personal_missions_config.VEHICLE_CLASS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": []
}

### personal_missions_config.VISIBLE_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BATTLE", 
    "HANGAR"
  ], 
  "bases": []
}

### personal_missions_config.getQuestConfig

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/personal_missions_config.py", 
    "first_line": 25429, 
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

- personal_missions_config.ASSIST_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions_config.ATTACK_REASON — DECLARES_METHOD → personal_missions_config.ATTACK_REASON.getIndex (Runtime class dictionary)
- personal_missions_config.ATTACK_REASON — DECLARES_METHOD → personal_missions_config.ATTACK_REASON.getValue (Runtime class dictionary)
- personal_missions_config.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions_config.CRIT_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- personal_missions_config.DESCRIPTIONS — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:15Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 6 relationships.
