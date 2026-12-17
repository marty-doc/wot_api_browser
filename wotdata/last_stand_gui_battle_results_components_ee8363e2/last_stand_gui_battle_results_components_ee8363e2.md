# last_stand.gui.battle_results.components runtime API

- Module: last_stand.gui.battle_results.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:22Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_results.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DEATH_REASON_ALIVE", 
    "INVALID_BATTLE_PLACE", 
    "LSAfkSortKey", 
    "LSBattleFinishResultBlock", 
    "LSBattlesTeamStatsBlock", 
    "LSCompletedDifficultyMissions", 
    "LSEffectivenessPointsItem", 
    "LSGeometryIdItem", 
    "LSObeliskPointsItem", 
    "LSPhaseItem", 
    "LSPhasesCountItem", 
    "LSPrevBestMissionsCountItem", 
    "LSTimeItem", 
    "LSVehicleStatsBlock", 
    "PersonalFirstTeamItemSortKey", 
    "absolute_import", 
    "base", 
    "cmp", 
    "common", 
    "parseTypeID", 
    "sort_keys"
  ]
}

### last_stand.gui.battle_results.components.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.battle_results.components.INVALID_BATTLE_PLACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.battle_results.components.LSAfkSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "_isAfk"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys.TeamItemSortKey"
  ]
}

### last_stand.gui.battle_results.components.LSAfkSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSAfkSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSAfkSortKey._isAfk

- Kind: method
- Signature: (info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSAfkSortKey", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "finishReasonClarificationLabel", 
    "finishReasonLabel", 
    "fullResultLabel", 
    "setRecord", 
    "shortResultLabel"
  ], 
  "bases": [
    "gui.battle_results.components.common.RegularFinishResultBlock"
  ]
}

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonClarificationLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.fullResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSBattleFinishResultBlock.shortResultLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSBattleFinishResultBlock"
}

### last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSCompletedDifficultyMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSCompletedDifficultyMissions._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSCompletedDifficultyMissions", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSEffectivenessPointsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSEffectivenessPointsItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSEffectivenessPointsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSGeometryIdItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSGeometryIdItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSGeometryIdItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSObeliskPointsItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSObeliskPointsItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSObeliskPointsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSPhaseItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSPhaseItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSPhaseItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSPhasesCountItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSPhasesCountItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSPhasesCountItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSTimeItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### last_stand.gui.battle_results.components.LSTimeItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSTimeItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "badgeID", 
    "badgeSuffixID", 
    "clanAbbrev", 
    "damageDealt", 
    "deathReason", 
    "hasPenalties", 
    "isOwnSquad", 
    "isPlayer", 
    "killerName", 
    "kills", 
    "playerDBID", 
    "playerName", 
    "progressPoints", 
    "respawnsCount", 
    "setRecord", 
    "squadID", 
    "vehicleCD", 
    "vehicleIsIGR", 
    "vehicleLvl", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleType"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeSuffixID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.hasPenalties

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.isOwnSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.isPlayer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.killerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerDBID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.progressPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.respawnsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.squadID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleIsIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleShortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.battle_results.components.LSVehicleStatsBlock"
}

### last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cmp", 
    "_sortKey"
  ], 
  "bases": [
    "gui.battle_results.reusable.sort_keys.TeamItemSortKey"
  ]
}

### last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/battle_results/components.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.battle_results.components.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "cmp(x, y) -> integer\n\nReturn negative if x<y, zero if x==y, positive if x>y.", 
    "kind": "native_callable"
  }
}

### last_stand.gui.battle_results.components.parseTypeID

- Kind: function
- Signature: (typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "typeID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ArenaType.py", 
    "first_line": 134, 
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

- last_stand.gui.battle_results.components.LSAfkSortKey — DECLARES_METHOD → last_stand.gui.battle_results.components.LSAfkSortKey._cmp (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSAfkSortKey — DECLARES_METHOD → last_stand.gui.battle_results.components.LSAfkSortKey._isAfk (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSAfkSortKey — INHERITS → gui.battle_results.reusable.sort_keys.TeamItemSortKey (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock — DECLARES_METHOD → last_stand.gui.battle_results.components.LSBattleFinishResultBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonClarificationLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSBattleFinishResultBlock.finishReasonLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSBattleFinishResultBlock.fullResultLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSBattleFinishResultBlock.shortResultLabel (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSBattleFinishResultBlock — INHERITS → gui.battle_results.components.common.RegularFinishResultBlock (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock — DECLARES_METHOD → last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSBattlesTeamStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSCompletedDifficultyMissions — DECLARES_METHOD → last_stand.gui.battle_results.components.LSCompletedDifficultyMissions._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSCompletedDifficultyMissions — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSEffectivenessPointsItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSEffectivenessPointsItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSEffectivenessPointsItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSGeometryIdItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSGeometryIdItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSGeometryIdItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSObeliskPointsItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSObeliskPointsItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSObeliskPointsItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSPhaseItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSPhaseItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSPhaseItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSPhasesCountItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSPhasesCountItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSPhasesCountItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSPrevBestMissionsCountItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSTimeItem — DECLARES_METHOD → last_stand.gui.battle_results.components.LSTimeItem._convert (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSTimeItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_METHOD → last_stand.gui.battle_results.components.LSVehicleStatsBlock.setRecord (Runtime class dictionary)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.badgeSuffixID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.clanAbbrev (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.damageDealt (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.deathReason (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.hasPenalties (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.isOwnSquad (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.isPlayer (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.killerName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.kills (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerDBID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.playerName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.progressPoints (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.respawnsCount (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.squadID (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleCD (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleIsIGR (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleLvl (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — DECLARES_PROPERTY → last_stand.gui.battle_results.components.LSVehicleStatsBlock.vehicleType (Runtime property descriptor)
- last_stand.gui.battle_results.components.LSVehicleStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey — DECLARES_METHOD → last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey._cmp (Runtime class dictionary)
- last_stand.gui.battle_results.components.PersonalFirstTeamItemSortKey — INHERITS → gui.battle_results.reusable.sort_keys.TeamItemSortKey (Runtime class __bases__)
- last_stand.gui.battle_results.components — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- last_stand.gui.battle_results.components — IMPORTS → gui.battle_results.components.common (Runtime module namespace reference)
- last_stand.gui.battle_results.components — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:22Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 55 relationships.
