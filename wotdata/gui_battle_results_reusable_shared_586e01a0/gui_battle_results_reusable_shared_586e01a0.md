# gui.battle_results.reusable.shared runtime API

- Module: gui.battle_results.reusable.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:29Z
- Symbols: 210
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CRIT_MASK_SUB_TYPES", 
    "DB_ID_TO_RECORD", 
    "DEATH_REASON_ALIVE", 
    "FairplayViolationsInfo", 
    "ItemInfo", 
    "LOG_CURRENT_EXCEPTION", 
    "MARK_OF_MASTERY", 
    "TeamBasesInfo", 
    "UnpackedInfo", 
    "Vehicle", 
    "VehicleDetailedInfo", 
    "VehicleSummarizeInfo", 
    "_VehicleInfo", 
    "achievements", 
    "critsParserGenerator", 
    "findFirst", 
    "functools", 
    "getAchievementFactory", 
    "getFairPlayViolationName", 
    "layouts", 
    "makeAchievementFromPersonal", 
    "makeCritsInfo", 
    "makeMarkOfMasteryFromPersonal", 
    "no_key_error", 
    "operator", 
    "sort_keys", 
    "unionCritsInfo", 
    "vehicles_core"
  ]
}

### gui.battle_results.reusable.shared.CRIT_MASK_SUB_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CRITICAL_DEVICES", 
    "DESTROYED_DEVICES", 
    "DESTROYED_TANKMENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_results.reusable.shared.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_penaltiesInPercent", 
    "_penaltiesMask", 
    "_violationsMask", 
    "_warningsMask", 
    "getPenaltyDetails", 
    "getPenaltyName", 
    "getViolationName", 
    "getWarningName", 
    "hasPenalties", 
    "hasViolations", 
    "hasWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getViolationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.getWarningName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.hasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.hasViolations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.FairplayViolationsInfo.hasWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.FairplayViolationsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.ItemInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_ItemInfo__wasInBattle", 
    "wasInBattle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.shared.ItemInfo.wasInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.ItemInfo"
}

### gui.battle_results.reusable.shared.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.MARK_OF_MASTERY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.reusable.shared.TeamBasesInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TeamBasesInfo__capturePoints", 
    "_TeamBasesInfo__droppedCapturePoints", 
    "capturePoints", 
    "droppedCapturePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.shared.TeamBasesInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.TeamBasesInfo"
}

### gui.battle_results.reusable.shared.TeamBasesInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.TeamBasesInfo"
}

### gui.battle_results.reusable.shared.UnpackedInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_UnpackedInfo__unpackedItemsIDs", 
    "_addUnpackedItemID", 
    "getNumberOfUnpackedItems", 
    "hasUnpackedItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.shared.UnpackedInfo._addUnpackedItemID

- Kind: method
- Signature: (self, itemUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.UnpackedInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemUniqueID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.UnpackedInfo.getNumberOfUnpackedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.UnpackedInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.UnpackedInfo.hasUnpackedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.UnpackedInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 109, 
  "attribute_names": [
    "_achievedLevel", 
    "_achievementsIDs", 
    "_artilleryFortEquipDamageDealt", 
    "_capturePoints", 
    "_critsInfo", 
    "_damageAssistedRadio", 
    "_damageAssistedStun", 
    "_damageAssistedTrack", 
    "_damageBlockedByArmor", 
    "_damageDealt", 
    "_damaged", 
    "_deathCount", 
    "_destructiblesDamageDealt", 
    "_destructiblesNumDestroyed", 
    "_directEnemyHits", 
    "_directHits", 
    "_directHitsReceived", 
    "_droppedCapturePoints", 
    "_equipmentDamageAssisted", 
    "_equipmentDamageDealt", 
    "_explosionHits", 
    "_explosionHitsReceived", 
    "_fire", 
    "_isKilledByTeamKiller", 
    "_isTeamKiller", 
    "_killerID", 
    "_kills", 
    "_mileage", 
    "_noDamageDirectHitsReceived", 
    "_numDefended", 
    "_numRecovered", 
    "_piercingEnemyHits", 
    "_piercings", 
    "_piercingsReceived", 
    "_respawns", 
    "_rickochetsReceived", 
    "_rollouts", 
    "_setSharedRecords", 
    "_shots", 
    "_sniperDamageDealt", 
    "_spotted", 
    "_stunDuration", 
    "_stunNum", 
    "_targetKills", 
    "_tdamageDealt", 
    "_tkills", 
    "_vehicle", 
    "_vehicleNumCaptured", 
    "_xp", 
    "_xpForAssist", 
    "_xpForAttack", 
    "_xpOther", 
    "_xpPenalty", 
    "achievedLevel", 
    "achievementsIDs", 
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "haveInteractionDetails", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "makeForEnemy", 
    "makeForVehicle", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo._setSharedRecords

- Kind: method
- Signature: (cls, info, records)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "info", 
      "records"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.achievedLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.achievementsIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.artilleryFortEquipDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.critsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.critsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedRadio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.damaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.deathCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.destructiblesDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.directEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.directHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.haveInteractionDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForEnemy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForVehicle

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numCaptured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.numRecovered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.piercings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.rickochetsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.rollouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.targetKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.tdamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAssist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAttack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpOther

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleDetailedInfo.xpPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleDetailedInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_VehicleSummarizeInfo__avatar", 
    "_VehicleSummarizeInfo__vehicles", 
    "_accumulate", 
    "_collectToDict", 
    "_collectToSet", 
    "_findFirstNoZero", 
    "_findMaxInt", 
    "_getAtrributeGenerator", 
    "achievementsIDs", 
    "addAvatarInfo", 
    "addVehicleInfo", 
    "artilleryFortEquipDamageDealt", 
    "avatar", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "deathReason", 
    "destructiblesDamageDealt", 
    "directEnemyHits", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getAchievements", 
    "getVehiclesIterator", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercingEnemyHits", 
    "piercings", 
    "piercingsReceived", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "vehicles", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared._VehicleInfo"
  ]
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._accumulate

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToDict

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToSet

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._findFirstNoZero

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._findMaxInt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attr", 
      "start"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo._getAtrributeGenerator

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attr"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.achievementsIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.addAvatarInfo

- Kind: method
- Signature: (self, avatar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "avatar"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.addVehicleInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "info"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.artilleryFortEquipDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.avatar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedRadio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.damaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.destructiblesDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.directEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.getVehiclesIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 1193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numCaptured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.numRecovered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingEnemyHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.rickochetsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.rollouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.targetKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.tdamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAssist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAttack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpOther

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared.VehicleSummarizeInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "_deathReason", 
    "_player", 
    "_vehicleID", 
    "achievementsIDs", 
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "critsCount", 
    "critsInfo", 
    "damageAssisted", 
    "damageAssistedRadio", 
    "damageAssistedStun", 
    "damageAssistedTrack", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damaged", 
    "deathCount", 
    "deathReason", 
    "destructiblesDamageDealt", 
    "directHits", 
    "directHitsReceived", 
    "droppedCapturePoints", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getOrderByClass", 
    "isKilledByTeamKiller", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "numCaptured", 
    "numDefended", 
    "numDestroyed", 
    "numRecovered", 
    "piercings", 
    "piercingsReceived", 
    "player", 
    "respawns", 
    "rickochetsReceived", 
    "rollouts", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "targetKills", 
    "tdamageDealt", 
    "tkills", 
    "vehicle", 
    "vehicleID", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther", 
    "xpPenalty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.shared._VehicleInfo.achievementsIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.artilleryFortEquipDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.critsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.critsInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damageAssistedRadio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damageAssistedTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.damaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.deathCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.destructiblesDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.directHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.droppedCapturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.getOrderByClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared._VehicleInfo.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.numCaptured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.numDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.numRecovered

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.piercings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.rickochetsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.rollouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.targetKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.tdamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.xpForAssist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.xpForAttack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.xpOther

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared._VehicleInfo.xpPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.shared._VehicleInfo"
}

### gui.battle_results.reusable.shared.critsParserGenerator

- Kind: function
- Signature: (mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mask"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/crits_mask_parser.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "record", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.getFairPlayViolationName

- Kind: function
- Signature: (violationsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "violationsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/account_shared.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.makeAchievementFromPersonal

- Kind: function
- Signature: (results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "results"
    ], 
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.makeCritsInfo

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.makeMarkOfMasteryFromPersonal

- Kind: function
- Signature: (results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "results"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.no_key_error

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.shared.unionCritsInfo

- Kind: function
- Signature: (destination, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "destination", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/shared.py", 
    "first_line": 90, 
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

- gui.battle_results.reusable.shared.CRIT_MASK_SUB_TYPES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyDetails (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.getPenaltyName (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.getViolationName (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.getWarningName (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.hasViolations (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.FairplayViolationsInfo.hasWarnings (Runtime class dictionary)
- gui.battle_results.reusable.shared.FairplayViolationsInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.ItemInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.ItemInfo.wasInBattle (Runtime property descriptor)
- gui.battle_results.reusable.shared.ItemInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.TeamBasesInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.TeamBasesInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.TeamBasesInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.TeamBasesInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.TeamBasesInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.UnpackedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.UnpackedInfo._addUnpackedItemID (Runtime class dictionary)
- gui.battle_results.reusable.shared.UnpackedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.UnpackedInfo.getNumberOfUnpackedItems (Runtime class dictionary)
- gui.battle_results.reusable.shared.UnpackedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.UnpackedInfo.hasUnpackedItems (Runtime class dictionary)
- gui.battle_results.reusable.shared.UnpackedInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleDetailedInfo._setSharedRecords (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleDetailedInfo.haveInteractionDetails (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForEnemy (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleDetailedInfo.makeForVehicle (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.achievedLevel (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleDetailedInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleDetailedInfo — INHERITS → gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo._accumulate (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToDict (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo._collectToSet (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo._findFirstNoZero (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo._findMaxInt (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo._getAtrributeGenerator (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo.addAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo.addVehicleInfo (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo.getAchievements (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_METHOD → gui.battle_results.reusable.shared.VehicleSummarizeInfo.getVehiclesIterator (Runtime class dictionary)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.avatar (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.directEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingEnemyHits (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.vehicles (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared.VehicleSummarizeInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.shared.VehicleSummarizeInfo — INHERITS → gui.battle_results.reusable.shared._VehicleInfo (Runtime class __bases__)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_METHOD → gui.battle_results.reusable.shared._VehicleInfo.getOrderByClass (Runtime class dictionary)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.achievementsIDs (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.capturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.critsCount (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.critsInfo (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damageAssistedRadio (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damageAssistedTrack (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.damaged (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.deathCount (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.deathReason (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.directHits (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.directHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.droppedCapturePoints (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.explosionHits (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.isTeamKiller (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.killerID (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.kills (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.mileage (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.numCaptured (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.numDestroyed (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.numRecovered (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.piercings (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.piercingsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.player (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.respawns (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.rickochetsReceived (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.rollouts (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.shots (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.spotted (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.stunDuration (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.stunNum (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.targetKills (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.tdamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.tkills (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.vehicle (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.vehicleID (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.xp (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.xpForAssist (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.xpForAttack (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.xpOther (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — DECLARES_PROPERTY → gui.battle_results.reusable.shared._VehicleInfo.xpPenalty (Runtime property descriptor)
- gui.battle_results.reusable.shared._VehicleInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.shared — IMPORTS → dossiers2.ui.achievements (Runtime module namespace reference)
- gui.battle_results.reusable.shared — IMPORTS → dossiers2.ui.layouts (Runtime module namespace reference)
- gui.battle_results.reusable.shared — IMPORTS → functools (Runtime module namespace reference)
- gui.battle_results.reusable.shared — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.reusable.shared — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.battle_results.reusable.shared — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.battle_results.reusable.shared — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:29Z | runtime_introspection | Read-only REPL inventory: 210 symbols and 204 relationships.
