# dossiers2.custom runtime API

- Module: dossiers2.custom
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:13Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### dossiers2.custom

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "account_layout", 
    "battle_statistics_layouts", 
    "builders", 
    "cache", 
    "clan_layout", 
    "club_layout", 
    "collector20", 
    "comp7_helpers", 
    "config", 
    "dependencies", 
    "helpers", 
    "init", 
    "layouts", 
    "records", 
    "tankman_layout", 
    "tankmen_dossier1_updater", 
    "updaters", 
    "utils", 
    "vehicle_layout"
  ]
}

### dossiers2.custom.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dossiers2/custom/__init__.py", 
    "first_line": 5, 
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

- dossiers2.custom — IMPORTS → dossiers2.custom.account_layout (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.battle_statistics_layouts (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.builders (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.cache (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.clan_layout (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.club_layout (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.collector20 (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.comp7_helpers (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.config (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.dependencies (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.helpers (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.layouts (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.records (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.tankman_layout (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.tankmen_dossier1_updater (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.updaters (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.utils (Runtime module namespace reference)
- dossiers2.custom — IMPORTS → dossiers2.custom.vehicle_layout (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:13Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 18 relationships.
