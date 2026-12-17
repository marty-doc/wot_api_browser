# gui.game_loading.resources.cdn.consts runtime API

- Module: gui.game_loading.resources.cdn.consts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:12Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.cdn.consts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CDN_CACHE_SYNC_TIMEOUT", 
    "DOWNLOAD_SLIDES_MULTIPLAYER", 
    "MAX_CONFIG_SEQUENCES_COUNT", 
    "MAX_CONFIG_SEQUENCE_SLIDES_COUNT", 
    "MIN_SLIDES_COUNT_TO_VIEW", 
    "NEWBIES_BATTLES_LIMIT", 
    "SequenceCohorts", 
    "SequenceOrders", 
    "enum", 
    "typing"
  ]
}

### gui.game_loading.resources.cdn.consts.CDN_CACHE_SYNC_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_loading.resources.cdn.consts.DOWNLOAD_SLIDES_MULTIPLAYER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.MAX_CONFIG_SEQUENCES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.MAX_CONFIG_SEQUENCE_SLIDES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.MIN_SLIDES_COUNT_TO_VIEW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.NEWBIES_BATTLES_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.resources.cdn.consts.SequenceCohorts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "NEWBIES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDefaults"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.resources.cdn.consts.SequenceCohorts.getDefaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.cdn.consts.SequenceCohorts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/cdn/consts.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.cdn.consts.SequenceOrders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "RANDOM", 
    "SUBSEQUENTLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.resources.cdn.consts.SequenceCohorts — DECLARES_METHOD → gui.game_loading.resources.cdn.consts.SequenceCohorts.getDefaults (Runtime class dictionary)
- gui.game_loading.resources.cdn.consts.SequenceCohorts — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceCohorts — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceOrders — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts.SequenceOrders — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.resources.cdn.consts — IMPORTS → enum (Runtime module namespace reference)
- gui.game_loading.resources.cdn.consts — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:12Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
