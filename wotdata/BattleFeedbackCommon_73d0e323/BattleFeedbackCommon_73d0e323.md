# BattleFeedbackCommon runtime API

- Module: BattleFeedbackCommon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:33Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### BattleFeedbackCommon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "BATTLE_EVENTS_PROCESSING_TIMEOUT", 
    "BATTLE_EVENT_TYPE", 
    "CAPTURE_BLOCKED_POINTS_TO_REPORT", 
    "CAPTURE_BLOCKED_SESSION_TIMEOUT", 
    "CAPTURE_POINTS_TO_REPORT", 
    "NONE_SHELL_TYPE", 
    "_toSignedInt", 
    "absolute_import"
  ]
}

### BattleFeedbackCommon.ATTACK_REASON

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

### BattleFeedbackCommon.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.ATTACK_REASON", 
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

### BattleFeedbackCommon.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.ATTACK_REASON", 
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

### BattleFeedbackCommon.BATTLE_EVENTS_PROCESSING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### BattleFeedbackCommon.BATTLE_EVENT_TYPE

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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.packCrits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.packDamage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.packVisibility

- Kind: method
- Signature: (isVisible, isDirect, isRoleAction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackAttackReason

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackCrits

- Kind: method
- Signature: (packedCrits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackEntityDamage

- Kind: method
- Signature: (packedDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackVisibility

- Kind: method
- Signature: (packedVisibility)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BattleFeedbackCommon.BATTLE_EVENT_TYPE", 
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

### BattleFeedbackCommon.CAPTURE_BLOCKED_POINTS_TO_REPORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleFeedbackCommon.CAPTURE_BLOCKED_SESSION_TIMEOUT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### BattleFeedbackCommon.CAPTURE_POINTS_TO_REPORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleFeedbackCommon.NONE_SHELL_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleFeedbackCommon._toSignedInt

- Kind: function
- Signature: (value, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BattleFeedbackCommon.py", 
    "first_line": 23, 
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

- BattleFeedbackCommon.ATTACK_REASON — DECLARES_METHOD → BattleFeedbackCommon.ATTACK_REASON.getIndex (Runtime class dictionary)
- BattleFeedbackCommon.ATTACK_REASON — DECLARES_METHOD → BattleFeedbackCommon.ATTACK_REASON.getValue (Runtime class dictionary)
- BattleFeedbackCommon.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.packCrits (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.packDamage (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.packVisibility (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackAttackReason (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackCrits (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackDamage (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackEntityDamage (Runtime class dictionary)
- BattleFeedbackCommon.BATTLE_EVENT_TYPE — DECLARES_METHOD → BattleFeedbackCommon.BATTLE_EVENT_TYPE.unpackVisibility (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:33Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 11 relationships.
