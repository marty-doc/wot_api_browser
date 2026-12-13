# items.tankmen_cfg runtime API

- Module: items.tankmen_cfg
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:51Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### items.tankmen_cfg

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ITEM_DEFS_PATH", 
    "TYPE_CHECKING", 
    "_g_autoFillConfig", 
    "_g_loreConfig", 
    "absolute_import", 
    "getAutoFillConfig", 
    "getLoreConfig", 
    "skills_readers", 
    "tankmen_readers"
  ]
}

### items.tankmen_cfg.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen_cfg.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.tankmen_cfg._g_autoFillConfig

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.tankmen_cfg._g_loreConfig

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.tankmen_cfg.getAutoFillConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.tankmen_cfg.getLoreConfig

- Kind: function
- Signature: ()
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

- items.tankmen_cfg — IMPORTS → items.readers.skills_readers (Runtime module namespace reference)
- items.tankmen_cfg — IMPORTS → items.readers.tankmen_readers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:51Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 2 relationships.
