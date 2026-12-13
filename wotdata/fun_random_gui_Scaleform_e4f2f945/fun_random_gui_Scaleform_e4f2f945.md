# fun_random.gui.Scaleform runtime API

- Module: fun_random.gui.Scaleform
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:30Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FUNRANDOM_ALIASES", 
    "FunRandomTooltipConstants", 
    "absolute_import", 
    "daapi", 
    "registerFunRandomScaleform", 
    "registerLifecycleHandledSubViews", 
    "registerLobbyTooltipsBuilders", 
    "registerScaleformBattlePackages", 
    "registerScaleformLobbyPackages", 
    "sf_config"
  ]
}

### fun_random.gui.Scaleform.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.Scaleform.FUNRANDOM_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.FunRandomTooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FUN_RANDOM_CALENDAR_DAY", 
    "FUN_RANDOM_MODE_SELECTOR_CALENDAR_DAY", 
    "FUN_RANDOM_REWARDS", 
    "LOBBY_TOOLTIPS_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.Scaleform.registerFunRandomScaleform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.registerLifecycleHandledSubViews

- Kind: function
- Signature: (subViews)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.registerLobbyTooltipsBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.registerScaleformBattlePackages

- Kind: function
- Signature: (guiType, packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.registerScaleformLobbyPackages

- Kind: function
- Signature: (packages)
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

- fun_random.gui.Scaleform.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.gui.Scaleform.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.Scaleform.FUNRANDOM_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.FunRandomTooltipConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.Scaleform — IMPORTS → fun_random.gui.Scaleform.daapi (Runtime module namespace reference)
- fun_random.gui.Scaleform — IMPORTS → gui.Scaleform.daapi.settings.config (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:30Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 6 relationships.
