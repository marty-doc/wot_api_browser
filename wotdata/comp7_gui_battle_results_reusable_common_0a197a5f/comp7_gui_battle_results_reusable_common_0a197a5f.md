# comp7.gui.battle_results.reusable.common runtime API

- Module: comp7.gui.battle_results.reusable.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:44Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### comp7.gui.battle_results.reusable.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CommonInfo", 
    "Comp7CommonInfo", 
    "absolute_import"
  ]
}

### comp7.gui.battle_results.reusable.common.CommonInfo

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

### comp7.gui.battle_results.reusable.common.CommonInfo.arenaBonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.arenaGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.arenaSubTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.arenaType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.arenaTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.canTakeSquadXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo", 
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

### comp7.gui.battle_results.reusable.common.CommonInfo.checkBonusCaps

- Kind: method
- Signature: (self, *bonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo", 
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

### comp7.gui.battle_results.reusable.common.CommonInfo.finishAllPlayersLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.finishReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.getArenaIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo", 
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

### comp7.gui.battle_results.reusable.common.CommonInfo.getBotInfo

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo", 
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

### comp7.gui.battle_results.reusable.common.CommonInfo.getBots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo", 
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

### comp7.gui.battle_results.reusable.common.CommonInfo.isSquadSupported

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo", 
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

### comp7.gui.battle_results.reusable.common.CommonInfo.numDefended

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.CommonInfo.winnerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.CommonInfo"
}

### comp7.gui.battle_results.reusable.common.Comp7CommonInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Comp7CommonInfo__bannedVehicles", 
    "bannedVehicles"
  ], 
  "bases": [
    "gui.battle_results.reusable.common.CommonInfo"
  ]
}

### comp7.gui.battle_results.reusable.common.Comp7CommonInfo.bannedVehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.battle_results.reusable.common.Comp7CommonInfo"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → comp7.gui.battle_results.reusable.common.CommonInfo.canTakeSquadXP (Runtime class dictionary)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → comp7.gui.battle_results.reusable.common.CommonInfo.checkBonusCaps (Runtime class dictionary)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → comp7.gui.battle_results.reusable.common.CommonInfo.getArenaIcon (Runtime class dictionary)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → comp7.gui.battle_results.reusable.common.CommonInfo.getBotInfo (Runtime class dictionary)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → comp7.gui.battle_results.reusable.common.CommonInfo.getBots (Runtime class dictionary)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_METHOD → comp7.gui.battle_results.reusable.common.CommonInfo.isSquadSupported (Runtime class dictionary)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.arenaBonusType (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.arenaGuiType (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.arenaSubTypeName (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.arenaType (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.arenaTypeID (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.arenaVisitor (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.battleModifiers (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.finishAllPlayersLeft (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.finishReason (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.numDefended (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.CommonInfo.winnerTeam (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.CommonInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- comp7.gui.battle_results.reusable.common.Comp7CommonInfo — DECLARES_PROPERTY → comp7.gui.battle_results.reusable.common.Comp7CommonInfo.bannedVehicles (Runtime property descriptor)
- comp7.gui.battle_results.reusable.common.Comp7CommonInfo — INHERITS → gui.battle_results.reusable.common.CommonInfo (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:44Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
