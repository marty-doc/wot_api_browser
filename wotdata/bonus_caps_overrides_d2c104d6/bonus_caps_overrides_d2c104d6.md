# bonus_caps_overrides runtime API

- Module: bonus_caps_overrides
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:07Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### bonus_caps_overrides

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALLOWED_ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "BonusCapsConst", 
    "Dict", 
    "Optional", 
    "Set", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_readOperations", 
    "absolute_import", 
    "readBonusCapsOverrides", 
    "viewitems"
  ]
}

### bonus_caps_overrides.BonusCapsConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bonus_caps_overrides.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### bonus_caps_overrides.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### bonus_caps_overrides.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### bonus_caps_overrides.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### bonus_caps_overrides._readOperations

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bonus_caps_overrides.readBonusCapsOverrides

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bonus_caps_overrides.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- bonus_caps_overrides.BonusCapsConst — INHERITS → __builtin__.object (Runtime class __bases__)
- bonus_caps_overrides.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- bonus_caps_overrides.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- bonus_caps_overrides.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- bonus_caps_overrides.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- bonus_caps_overrides.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:19Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.
