# gui.battle_results.presenters.packers.battle_info runtime API

- Module: gui.battle_results.presenters.packers.battle_info
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:36Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.battle_info

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleInfo", 
    "IBattleResultsPacker", 
    "_RECORD", 
    "getArenaNameStr", 
    "getRegularFinishResultResource"
  ]
}

### gui.battle_results.presenters.packers.battle_info.BattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getFinishReasonResource", 
    "_getWinStatus", 
    "_packTeamResult", 
    "packModel"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
  ]
}

### gui.battle_results.presenters.packers.battle_info.BattleInfo._getFinishReasonResource

- Kind: method
- Signature: (cls, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

### gui.battle_results.presenters.packers.battle_info.BattleInfo._getWinStatus

- Kind: method
- Signature: (cls, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

### gui.battle_results.presenters.packers.battle_info.BattleInfo._packTeamResult

- Kind: method
- Signature: (cls, model, reusable, results)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

### gui.battle_results.presenters.packers.battle_info.BattleInfo.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.BattleInfo"
}

### gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.battle_info._RECORD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ARENA_UNIQUE_ID", 
    "AVATARS", 
    "COMMON", 
    "COMMON_BOTS", 
    "PERSONAL", 
    "PERSONAL_AVATAR", 
    "PLAYERS", 
    "TOP_LEVEL_RECORDS", 
    "VEHICLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.battle_info.getArenaNameStr

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.presenters.packers.battle_info.getRegularFinishResultResource

- Kind: function
- Signature: (finishReason, teamResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.battle_info.BattleInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.battle_info.BattleInfo._getFinishReasonResource (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.battle_info.BattleInfo._getWinStatus (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.battle_info.BattleInfo._packTeamResult (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo — DECLARES_METHOD → gui.battle_results.presenters.packers.battle_info.BattleInfo.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.BattleInfo — INHERITS → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker (Runtime class __bases__)
- gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.battle_info.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.battle_info._RECORD — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:52Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
