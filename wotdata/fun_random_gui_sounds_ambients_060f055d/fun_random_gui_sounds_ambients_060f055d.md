# fun_random.gui.sounds.ambients runtime API

- Module: fun_random.gui.sounds.ambients
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:15Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.sounds.ambients

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BattleResultsEnv", 
    "FunRandomBattleResultsEnv", 
    "absolute_import"
  ]
}

### fun_random.gui.sounds.ambients.BattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearMusicEvent", 
    "_getLastWinStatus", 
    "_onMusicFinished", 
    "_sounds", 
    "sessionProvider", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### fun_random.gui.sounds.ambients.BattleResultsEnv._clearMusicEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

### fun_random.gui.sounds.ambients.BattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

### fun_random.gui.sounds.ambients.BattleResultsEnv._onMusicFinished

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

### fun_random.gui.sounds.ambients.BattleResultsEnv.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

### fun_random.gui.sounds.ambients.BattleResultsEnv.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.BattleResultsEnv"
}

### fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLastWinStatus"
  ], 
  "bases": [
    "gui.sounds.ambients.BattleResultsEnv"
  ]
}

### fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv._getLastWinStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv._clearMusicEvent (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv._onMusicFinished (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv.start (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.BattleResultsEnv.stop (Runtime class dictionary)
- fun_random.gui.sounds.ambients.BattleResultsEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv — DECLARES_METHOD → fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv._getLastWinStatus (Runtime class dictionary)
- fun_random.gui.sounds.ambients.FunRandomBattleResultsEnv — INHERITS → gui.sounds.ambients.BattleResultsEnv (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:33Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
