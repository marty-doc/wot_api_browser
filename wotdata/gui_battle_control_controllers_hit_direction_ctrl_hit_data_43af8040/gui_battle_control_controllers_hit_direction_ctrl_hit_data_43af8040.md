# gui.battle_control.controllers.hit_direction_ctrl.hit_data runtime API

- Module: gui.battle_control.controllers.hit_direction_ctrl.hit_data
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:20Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.hit_direction_ctrl.hit_data

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATTACK_REASON", 
    "ATTACK_REASON_INDICES", 
    "BitmaskHelper", 
    "HIT_FLAGS", 
    "HitData", 
    "INGAME_GUI", 
    "SimpleHitData", 
    "_HIT_YAW_MAX_SMOOTHING", 
    "_HIT_YAW_MIN_SMOOTHING", 
    "_NONE_PLAYER_ATTACK_REASON_TAG", 
    "absolute_import", 
    "i18n", 
    "math"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON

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

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getIndex

- Kind: method
- Signature: (cls, attackReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON", 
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

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getValue

- Kind: method
- Signature: (cls, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON", 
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

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "bitIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HP_DAMAGE", 
    "IS_ALLAY", 
    "IS_BATTLE_CONSUMABLES", 
    "IS_BLOCKED", 
    "IS_CRITICAL", 
    "IS_HIGH_EXPLOSIVE", 
    "IS_NON_PLAYER_ATTACK_REASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_HitData__attackReasonID", 
    "_HitData__attackerVehClassTag", 
    "_HitData__attackerVehName", 
    "_HitData__buildFlags", 
    "_HitData__critFlags", 
    "_HitData__critsCount", 
    "_HitData__damage", 
    "_HitData__friendlyFireMode", 
    "_HitData__hitFlags", 
    "_HitData__playerVehMaxHP", 
    "extend", 
    "getAttackerVehicleClassTag", 
    "getAttackerVehicleName", 
    "getCriticalFlags", 
    "getCritsCount", 
    "getDamage", 
    "getHitFlags", 
    "getPlayerVehicleMaxHP", 
    "isAttackerAlly", 
    "isBattleAbilityConsumable", 
    "isBattleConsumables", 
    "isBlocked", 
    "isCritical", 
    "isDamage", 
    "isFriendlyFire", 
    "isHighExplosive", 
    "isNonPlayerAttackReason"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData._HitData__buildFlags

- Kind: method
- Signature: (attackerID, damage, isAlly, isBlocked, critFlags, isHighExplosive, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "attackerID", 
      "damage", 
      "isAlly", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.extend

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleClassTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCriticalFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCritsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getHitFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getPlayerVehicleMaxHP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isAttackerAlly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleAbilityConsumable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isCritical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isFriendlyFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isHighExplosive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isNonPlayerAttackReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1091, 
  "attribute_names": [
    "AIM_ZOOM", 
    "ATTACKREASON_ARTILLERYPROTECTION", 
    "ATTACKREASON_ARTILLERY_SECTOR", 
    "ATTACKREASON_BOMBERS", 
    "BATTLECOMMUNICATION_HINT_DESCRIPTION", 
    "BATTLECOMMUNICATION_HINT_PRESS", 
    "BATTLEENDWARNING_TEXT", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_CANT_ADD_IN_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_BODY", 
    "BATTLEMESSENGER_TOXIC_BLACKLIST_REMOVE_FROM_BLACKLIST_HEADER", 
    "BATTLEMESSENGER_W2GT_WARNING_GETTINGDATAERROR", 
    "BATTLEMESSENGER_W2GT_WARNING_NODATA", 
    "BATTLEPROGRESS_HINT_DESCRIPTION", 
    "BATTLEPROGRESS_HINT_NOBINDINGKEY", 
    "BATTLEPROGRESS_HINT_PRESS", 
    "BATTLE_NOTIFIER_LOSE", 
    "BATTLE_NOTIFIER_TIE", 
    "BATTLE_NOTIFIER_WIN", 
    "BOT_BOSS", 
    "BOT_ELITE", 
    "BURNOUT_HINT_ENGINEDAMAGED", 
    "BURNOUT_HINT_ENGINEDAMAGEWARNING", 
    "CHAT_EXAMPLE_AFFIRMATIVE", 
    "CHAT_EXAMPLE_ATTACK_ENEMY", 
    "CHAT_EXAMPLE_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_ATK", 
    "CHAT_EXAMPLE_ATTENTION_TO_BASE_DEF", 
    "CHAT_EXAMPLE_ATTENTION_TO_CELL", 
    "CHAT_EXAMPLE_ATTENTION_TO_POSITION", 
    "CHAT_EXAMPLE_ENUM", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_ATK_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_EXAMPLE_GLOBAL_MSG_DEF_TIME", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_EAST", 
    "CHAT_EXAMPLE_GLOBAL_MSG_LANE_WEST", 
    "CHAT_EXAMPLE_GOING_THERE", 
    "CHAT_EXAMPLE_HELP_ME", 
    "CHAT_EXAMPLE_HELP_ME_EX", 
    "CHAT_EXAMPLE_NEGATIVE", 
    "CHAT_EXAMPLE_OVERHEATED_GUN", 
    "CHAT_EXAMPLE_POSITIVE", 
    "CHAT_EXAMPLE_RELOADING_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_GUN", 
    "CHAT_EXAMPLE_RELOADING_READY", 
    "CHAT_EXAMPLE_RELOADING_READY_CASSETTE", 
    "CHAT_EXAMPLE_RELOADING_UNAVAILABLE", 
    "CHAT_EXAMPLE_SPG_AIM_AREA", 
    "CHAT_EXAMPLE_SUPPORTING_ALLY", 
    "CHAT_EXAMPLE_THANKS", 
    "CHAT_EXAMPLE_TURN_BACK", 
    "CHAT_SHORTCUTS_AFFIRMATIVE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE", 
    "CHAT_SHORTCUTS_ATTACKING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ATTACKING_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_EMPTY", 
    "CHAT_SHORTCUTS_ATTACK_ENEMY_WITH_SPG_RELOADING", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_ATK_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_BASE_DEF_NUMBERED", 
    "CHAT_SHORTCUTS_ATTENTION_TO_CELL", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_ATK_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF", 
    "CHAT_SHORTCUTS_ATTENTION_TO_OBJECTIVE_DEF_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION", 
    "CHAT_SHORTCUTS_ATTENTION_TO_POSITION_GRIDINFO", 
    "CHAT_SHORTCUTS_DEFENDING_BASE", 
    "CHAT_SHORTCUTS_DEFENDING_BASE_NUMBERED", 
    "CHAT_SHORTCUTS_ENUM", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_ATK_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_FOCUS_HQ", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_SAVE_TANKS", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_DEF_TIME", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_CENTER", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_EAST", 
    "CHAT_SHORTCUTS_GLOBAL_MSG_LANE_WEST", 
    "CHAT_SHORTCUTS_GOING_THERE", 
    "CHAT_SHORTCUTS_GOING_THERE_GRIDINFO", 
    "CHAT_SHORTCUTS_HELP_ME", 
    "CHAT_SHORTCUTS_HELP_ME_EX", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET", 
    "CHAT_SHORTCUTS_MOVE_TO_TARGET_AUTOCOMMIT", 
    "CHAT_SHORTCUTS_NEGATIVE", 
    "CHAT_SHORTCUTS_OVERHEATED_GUN", 
    "CHAT_SHORTCUTS_POSITIVE", 
    "CHAT_SHORTCUTS_RELOADING_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_GUN", 
    "CHAT_SHORTCUTS_RELOADING_READY", 
    "CHAT_SHORTCUTS_RELOADING_READY_CASSETTE", 
    "CHAT_SHORTCUTS_RELOADING_UNAVAILABLE", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_EMPTY_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_GRIDINFO", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING", 
    "CHAT_SHORTCUTS_SPG_AIM_AREA_RELOADING_GRIDINFO", 
    "CHAT_SHORTCUTS_SUPPORTING_ALLY", 
    "CHAT_SHORTCUTS_THANKS", 
    "CHAT_SHORTCUTS_TURN_BACK", 
    "COLORSETTINGSTIPPANEL_BTNLABEL", 
    "COMMANDERCAM_HINT_DESCRIPTION", 
    "CONSUMABLES_PANEL_EQUIPMENT_COOLDOWNSECONDS", 
    "CONSUMABLES_PANEL_EQUIPMENT_TOOLTIP_EMPTY", 
    "COUNTRIBBONS_MULTISEPARATOR", 
    "CRUISE_CTRL_SPEEDMETRIC", 
    "DAMAGEINDICATOR_FRIENDLYFIRE_NODAMAGELABEL", 
    "DAMAGEINDICATOR_MULTIPLIER", 
    "DAMAGELOG_MULTIPLIER", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_CR", 
    "DAMAGELOG_SHELLTYPE_ARMOR_PIERCING_HE", 
    "DAMAGELOG_SHELLTYPE_HIGH_EXPLOSIVE", 
    "DAMAGELOG_SHELLTYPE_HOLLOW_CHARGE", 
    "DAMAGE_PANEL_CREW_COMMANDER_DESTROYED", 
    "DAMAGE_PANEL_CREW_COMMANDER_NORMAL", 
    "DAMAGE_PANEL_CREW_DRIVER_DESTROYED", 
    "DAMAGE_PANEL_CREW_DRIVER_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER1_NORMAL", 
    "DAMAGE_PANEL_CREW_GUNNER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_GUNNER2_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER1_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER1_NORMAL", 
    "DAMAGE_PANEL_CREW_LOADER2_DESTROYED", 
    "DAMAGE_PANEL_CREW_LOADER2_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN1_NORMAL", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_DESTROYED", 
    "DAMAGE_PANEL_CREW_RADIOMAN2_NORMAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_AMMOBAY_NORMAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_CHASSIS_NORMAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_ENGINE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_ENGINE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_FUELTANK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_GUN_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_GUN_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_GUN_NORMAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_RADIO_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_RADIO_NORMAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_SURVEYINGDEVICE_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TRACK_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TRACK_NORMAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_TURRETROTATOR_NORMAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_CRITICAL", 
    "DAMAGE_PANEL_DEVICES_WHEEL_DESTROYED", 
    "DAMAGE_PANEL_DEVICES_WHEEL_NORMAL", 
    "DANGER_ZONE_INDICATOR", 
    "DESTROYTIMER_LIFTOVER", 
    "DEVICES_AMMO_BAY", 
    "DEVICES_CHASSIS", 
    "DEVICES_ENGINE", 
    "DEVICES_FUEL_TANK", 
    "DEVICES_GUN", 
    "DEVICES_LEFT_TRACK", 
    "DEVICES_RADIO", 
    "DEVICES_RIGHT_TRACK", 
    "DEVICES_SURVEING_DEVICE", 
    "DEVICES_TRACK", 
    "DEVICES_TRACK_LEFT", 
    "DEVICES_TRACK_MAIN", 
    "DEVICES_TRACK_OUTER", 
    "DEVICES_TRACK_RIGHT", 
    "DEVICES_TURRET_ROTATOR", 
    "DEVICES_WHEEL", 
    "DEVMAPS_HINT_DESCRIPTION", 
    "DEVMAPS_HINT_PRESS", 
    "DEVMAPS_MAPINFO_INFO", 
    "DEVMAPS_MAPINFO_TEXT", 
    "DISTANCE_METERS", 
    "DYNAMICSQUAD_ALLY_ADD", 
    "DYNAMICSQUAD_ALLY_ANONYMIZED_CLAN", 
    "DYNAMICSQUAD_ALLY_ANONYMIZE

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_example

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_shortcuts

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.efficiencyribbons

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowBtnLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowDescText

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowSubHeader

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.siegeModeHint

- Kind: method
- Signature: (cls, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/INGAME_GUI.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SimpleHitData__attackerID", 
    "_SimpleHitData__soundName", 
    "_SimpleHitData__yaw", 
    "extend", 
    "getAttackerID", 
    "getSoundName", 
    "getYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.extend

- Kind: method
- Signature: (self, hitData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hitData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getAttackerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getSoundName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/hit_direction_ctrl/hit_data.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data._HIT_YAW_MAX_SMOOTHING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.hit_direction_ctrl.hit_data._HIT_YAW_MIN_SMOOTHING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getIndex (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON.getValue (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.ATTACK_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.add (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.remove (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HIT_FLAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData._HitData__buildFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleClassTag (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getAttackerVehicleName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCriticalFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getCritsCount (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getHitFlags (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.getPlayerVehicleMaxHP (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isAttackerAlly (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleAbilityConsumable (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBattleConsumables (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isBlocked (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isCritical (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isDamage (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isFriendlyFire (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isHighExplosive (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData.isNonPlayerAttackReason (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.HitData — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_example (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.chat_shortcuts (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.efficiencyribbons (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowBtnLabel (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowDescText (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowHeader (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.getRewardWindowSubHeader (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI.siegeModeHint (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.INGAME_GUI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.extend (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getAttackerID (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getSoundName (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData — DECLARES_METHOD → gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData.getYaw (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data.SimpleHitData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.hit_data — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:20Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
