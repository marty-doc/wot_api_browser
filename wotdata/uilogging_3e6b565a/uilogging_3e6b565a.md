# uilogging runtime API

- Module: uilogging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:53Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### uilogging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "absolute_import", 
    "advanced_achievement", 
    "base", 
    "clan_supply", 
    "constants", 
    "core", 
    "customization_3d_objects", 
    "dog_tags", 
    "easy_tank_equip", 
    "getUILoggingConfig", 
    "helpers", 
    "limited_ui", 
    "mods_statistic", 
    "newbie_hints", 
    "performance", 
    "player_satisfaction_rating", 
    "prebattle_highlights", 
    "seniority_awards", 
    "shop", 
    "vehicle_mechanics", 
    "wot_plus"
  ]
}

### uilogging.getUILoggingConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "manager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/__init__.py", 
    "first_line": 4, 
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

- uilogging — IMPORTS → uilogging.advanced_achievement (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.base (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.clan_supply (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.constants (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.core (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.customization_3d_objects (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.dog_tags (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.easy_tank_equip (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.helpers (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.limited_ui (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.mods_statistic (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.newbie_hints (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.performance (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.player_satisfaction_rating (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.prebattle_highlights (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.seniority_awards (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.shop (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.vehicle_mechanics (Runtime module namespace reference)
- uilogging — IMPORTS → uilogging.wot_plus (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:53Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 19 relationships.
