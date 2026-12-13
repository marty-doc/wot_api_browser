# post_mortem_common runtime API

- Module: post_mortem_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:23Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### post_mortem_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "LOG_ERROR", 
    "POSTMORTEM_FEATURES", 
    "POSTMORTEM_MODIFIERS", 
    "absolute_import", 
    "readPostMortemSection"
  ]
}

### post_mortem_common.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### post_mortem_common.POSTMORTEM_FEATURES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEATH_FREE_CAM", 
    "KILL_CAM", 
    "LOOK_AT_KILLER"
  ], 
  "bases": []
}

### post_mortem_common.POSTMORTEM_MODIFIERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "DEATH_FREE_CAM", 
    "KILL_CAM", 
    "POST_MORTEM"
  ], 
  "bases": []
}

### post_mortem_common.readPostMortemSection

- Kind: function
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:23Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 0 relationships.
