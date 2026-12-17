# gui.battle_results.reusable.common runtime API

- Module: gui.battle_results.reusable.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:26Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "ArenaType", 
    "BattleModifiers", 
    "CommonInfo", 
    "FINISH_REASON", 
    "PlayerInfo", 
    "_CAPS", 
    "_logger", 
    "arena_visitor", 
    "defaultdict", 
    "logging", 
    "preprocessBotName", 
    "shared", 
    "typing"
  ]
}

### gui.battle_results.reusable.common.ARENA_BONUS_TYPE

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

### gui.battle_results.reusable.common.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_results.reusable.common.BattleModifiers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattleModifiers__domain", 
    "_BattleModifiers__id", 
    "_BattleModifiers__makeId", 
    "_BattleModifiers__modifiers", 
    "_BattleModifiers__scope", 
    "_initFromConfig", 
    "_initFromDescr", 
    "clearConstantsModifications", 
    "clearVehicleModifications", 
    "descr", 
    "domain", 
    "get", 
    "getConstantsModification", 
    "getConstantsOriginal", 
    "getVehicleModification", 
    "getVsePlansByAspect", 
    "haveDomain", 
    "haveScope", 
    "id", 
    "retrieveDescr", 
    "scope"
  ], 
  "bases": [
    "battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable", 
    "battle_modifiers_common.battle_modifiers.BattleModifiers"
  ]
}

### gui.battle_results.reusable.common.BattleModifiers._BattleModifiers__makeId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers._initFromConfig

- Kind: method
- Signature: (self, config, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers._initFromDescr

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.clearConstantsModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.clearVehicleModifications

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.descr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.domain

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.get

- Kind: method
- Signature: (self, paramId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.getConstantsModification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.getConstantsOriginal

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.getVehicleModification

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.getVsePlansByAspect

- Kind: method
- Signature: (self, aspect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aspect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.haveDomain

- Kind: method
- Signature: (self, domain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "domain"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.haveScope

- Kind: method
- Signature: (self, scope)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.retrieveDescr

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descr", 
      "scope"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "31"
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.BattleModifiers.scope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.BattleModifiers", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/battle_modifiers.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_CommonInfo__arenaTypeID", 
    "_CommonInfo__arenaVisitor", 
    "_CommonInfo__battleModifiers", 
    "_CommonInfo__bonusCapsOverrides", 
    "_CommonInfo__bots", 
    "_CommonInfo__finishAllPlayersLeft", 
    "_CommonInfo__finishReason", 
    "_CommonInfo__numDefended", 
    "_CommonInfo__winnerTeam", 
    "arenaBonusType", 
    "arenaGuiType", 
    "arenaSubTypeName", 
    "arenaType", 
    "arenaTypeID", 
    "arenaVisitor", 
    "battleModifiers", 
    "canTakeSquadXP", 
    "checkBonusCaps", 
    "finishAllPlayersLeft", 
    "finishReason", 
    "getArenaIcon", 
    "getBotInfo", 
    "getBots", 
    "isSquadSupported", 
    "numDefended", 
    "winnerTeam"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.common.CommonInfo.arenaBonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.arenaGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.arenaSubTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.arenaType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.arenaTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.canTakeSquadXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo.checkBonusCaps

- Kind: method
- Signature: (self, *bonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo.finishAllPlayersLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.finishReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.getArenaIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subdir"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo.getBotInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo.getBots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo.isSquadSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.CommonInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/common.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.CommonInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.CommonInfo.winnerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.CommonInfo"
}

### gui.battle_results.reusable.common.FINISH_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AFK", 
    "ALLY_KILLED", 
    "BASE", 
    "DAMAGE_DEALT", 
    "DESTROYED_OBJECTS", 
    "DRAW_RESOLVED_REASONS", 
    "EXTERMINATION", 
    "FAILURE", 
    "FIRST_KILL", 
    "OBJECTIVES_COMPLETED", 
    "OWN_VEHICLE_DESTROYED", 
    "RIGGED_BATTLE", 
    "SURVIVORS_LEFT", 
    "TECHNICAL", 
    "TIMEOUT", 
    "UNKNOWN", 
    "WIN_POINTS", 
    "WIN_POINTS_CAP"
  ], 
  "bases": []
}

### gui.battle_results.reusable.common.PlayerInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_PlayerInfo__clanInfo", 
    "_PlayerInfo__dbID", 
    "_PlayerInfo__fakeName", 
    "_PlayerInfo__igrType", 
    "_PlayerInfo__isTeamKiller", 
    "_PlayerInfo__prebattleID", 
    "_PlayerInfo__realName", 
    "_PlayerInfo__tags", 
    "_PlayerInfo__team", 
    "addTag", 
    "clanAbbrev", 
    "clanDBID", 
    "clanInfo", 
    "dbID", 
    "fakeName", 
    "getFullName", 
    "getRegionCode", 
    "igrType", 
    "isAnonymized", 
    "lobbyContext", 
    "prebattleID", 
    "realName", 
    "squadIndex", 
    "tags", 
    "team"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

### gui.battle_results.reusable.common.PlayerInfo.addTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.PlayerInfo.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.clanDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.clanInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.dbID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.fakeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.PlayerInfo.getRegionCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.PlayerInfo.igrType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.isAnonymized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/players.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common.PlayerInfo.prebattleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.realName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common.PlayerInfo.team

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.common.PlayerInfo"
}

### gui.battle_results.reusable.common._CAPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 193, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

### gui.battle_results.reusable.common._CAPS.check

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common._CAPS.checkAll

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.common._CAPS.checkAny

- Kind: method
- Signature: (arenaBonusType, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_results.reusable.common._CAPS.get

- Kind: method
- Signature: (arenaBonusType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common._CAPS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_results.reusable.common._CAPS.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.common._CAPS", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/arena_bonus_type_caps.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.reusable.common._logger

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

### gui.battle_results.reusable.common.defaultdict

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

### gui.battle_results.reusable.common.preprocessBotName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/helpers/bots.py", 
    "first_line": 20, 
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

- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers._BattleModifiers__makeId (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers._initFromConfig (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers._initFromDescr (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.clearConstantsModifications (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.clearVehicleModifications (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.descr (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.domain (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.get (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.getConstantsModification (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.getConstantsOriginal (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.getVehicleModification (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.getVsePlansByAspect (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.haveDomain (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.haveScope (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.id (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.retrieveDescr (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — DECLARES_METHOD → gui.battle_results.reusable.common.BattleModifiers.scope (Runtime class dictionary)
- gui.battle_results.reusable.common.BattleModifiers — INHERITS → battle_modifiers_common.battle_modifiers.BattleModifiers (Runtime class __bases__)
- gui.battle_results.reusable.common.BattleModifiers — INHERITS → battle_modifiers_ext.battle_modifier.modifier_helpers.Serializable (Runtime class __bases__)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.common.CommonInfo.canTakeSquadXP (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.common.CommonInfo.checkBonusCaps (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.common.CommonInfo.getArenaIcon (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.common.CommonInfo.getBotInfo (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.common.CommonInfo.getBots (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → gui.battle_results.reusable.common.CommonInfo.isSquadSupported (Runtime class dictionary)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.arenaBonusType (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.arenaGuiType (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.arenaSubTypeName (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.arenaType (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.arenaTypeID (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.arenaVisitor (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.battleModifiers (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.finishAllPlayersLeft (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.finishReason (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.numDefended (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.CommonInfo.winnerTeam (Runtime property descriptor)
- gui.battle_results.reusable.common.CommonInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.common.PlayerInfo.addTag (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.common.PlayerInfo.getFullName (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.common.PlayerInfo.getRegionCode (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_METHOD → gui.battle_results.reusable.common.PlayerInfo.isAnonymized (Runtime class dictionary)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.clanAbbrev (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.clanDBID (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.clanInfo (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.dbID (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.fakeName (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.igrType (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.prebattleID (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.realName (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.tags (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — DECLARES_PROPERTY → gui.battle_results.reusable.common.PlayerInfo.team (Runtime property descriptor)
- gui.battle_results.reusable.common.PlayerInfo — INHERITS → gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.common._CAPS — DECLARES_METHOD → gui.battle_results.reusable.common._CAPS.check (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS — DECLARES_METHOD → gui.battle_results.reusable.common._CAPS.checkAll (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS — DECLARES_METHOD → gui.battle_results.reusable.common._CAPS.checkAny (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS — DECLARES_METHOD → gui.battle_results.reusable.common._CAPS.get (Runtime class dictionary)
- gui.battle_results.reusable.common._CAPS — DECLARES_METHOD → gui.battle_results.reusable.common._CAPS.init (Runtime class dictionary)
- gui.battle_results.reusable.common.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.battle_results.reusable.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.reusable.common — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.battle_results.reusable.common — IMPORTS → gui.battle_control.arena_visitor (Runtime module namespace reference)
- gui.battle_results.reusable.common — IMPORTS → gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable.common — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_results.reusable.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:26Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 64 relationships.
