# battle_royale_common runtime API

- Module: battle_royale_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:32Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### battle_royale_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BattleRoyaleVehicleStats", 
    "absolute_import", 
    "decimal_round", 
    "division", 
    "viewitems"
  ]
}

### battle_royale_common.BattleRoyaleVehicleStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_BattleRoyaleVehicleStats__DAMAGE_DEALT", 
    "_BattleRoyaleVehicleStats__DAMAGE_RECEIVED", 
    "_BattleRoyaleVehicleStats__DIRECT_HITS", 
    "_BattleRoyaleVehicleStats__END_INDEX", 
    "_BattleRoyaleVehicleStats__FRAGS", 
    "_BattleRoyaleVehicleStats__MAX_DAMAGE_DEALT", 
    "_BattleRoyaleVehicleStats__MAX_FRAGS", 
    "_BattleRoyaleVehicleStats__MAX_XP", 
    "_BattleRoyaleVehicleStats__SHOTS", 
    "_BattleRoyaleVehicleStats__SURVIVED_BATTLES", 
    "_BattleRoyaleVehicleStats__XP", 
    "_BattleRoyaleVehicleStats__checkAndInitData", 
    "_getAvgValue", 
    "addDamageDealt", 
    "addDamageReceived", 
    "addDirectHits", 
    "addFrags", 
    "addShots", 
    "addSurvivedBattles", 
    "addXP", 
    "getAchivedLevelSum", 
    "getAverageLevel", 
    "getAveragePosition", 
    "getAvgDamage", 
    "getAvgDamageReceived", 
    "getAvgFrags", 
    "getAvgXP", 
    "getBattlesCount", 
    "getDamageDealt", 
    "getDamageEfficiency", 
    "getDamageReceived", 
    "getDeathsCount", 
    "getFragsCount", 
    "getFragsEfficiency", 
    "getHitsCount", 
    "getHitsEfficiency", 
    "getLossesCount", 
    "getMaxDamage", 
    "getMaxFrags", 
    "getMaxXp", 
    "getPositionSum", 
    "getShotsCount", 
    "getSurvivedBattlesCount", 
    "getWinsCount", 
    "getXP", 
    "incrementLevel", 
    "incrementPlace", 
    "levels", 
    "places", 
    "rawData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale_common.BattleRoyaleVehicleStats._BattleRoyaleVehicleStats__checkAndInitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats._getAvgValue

- Kind: method
- Signature: (self, allOccurs, effectiveOccurs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allOccurs", 
      "effectiveOccurs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addDamageDealt

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addDamageReceived

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addDirectHits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addFrags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addShots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addSurvivedBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.addXP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAchivedLevelSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAverageLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAveragePosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAvgDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAvgDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAvgFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getDamageDealt

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getDamageEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getDamageReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getDeathsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getFragsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getFragsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getHitsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getHitsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getLossesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getMaxDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getMaxFrags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getMaxXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getPositionSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getShotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getSurvivedBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getWinsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.incrementLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.incrementPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/battle_royale_common.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.BattleRoyaleVehicleStats.levels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats"
}

### battle_royale_common.BattleRoyaleVehicleStats.places

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats"
}

### battle_royale_common.BattleRoyaleVehicleStats.rawData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale_common.BattleRoyaleVehicleStats"
}

### battle_royale_common.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale_common.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats._BattleRoyaleVehicleStats__checkAndInitData (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats._getAvgValue (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addDamageDealt (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addDamageReceived (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addDirectHits (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addFrags (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addShots (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addSurvivedBattles (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.addXP (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAchivedLevelSum (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAverageLevel (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAveragePosition (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAvgDamage (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAvgDamageReceived (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAvgFrags (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getAvgXP (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getBattlesCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getDamageDealt (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getDamageEfficiency (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getDamageReceived (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getDeathsCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getFragsCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getFragsEfficiency (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getHitsCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getHitsEfficiency (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getLossesCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getMaxDamage (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getMaxFrags (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getMaxXp (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getPositionSum (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getShotsCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getSurvivedBattlesCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getWinsCount (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.getXP (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.incrementLevel (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_METHOD → battle_royale_common.BattleRoyaleVehicleStats.incrementPlace (Runtime class dictionary)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_PROPERTY → battle_royale_common.BattleRoyaleVehicleStats.levels (Runtime property descriptor)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_PROPERTY → battle_royale_common.BattleRoyaleVehicleStats.places (Runtime property descriptor)
- battle_royale_common.BattleRoyaleVehicleStats — DECLARES_PROPERTY → battle_royale_common.BattleRoyaleVehicleStats.rawData (Runtime property descriptor)
- battle_royale_common.BattleRoyaleVehicleStats — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:32Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 40 relationships.
