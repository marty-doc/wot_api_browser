# fun_random.messenger.formatters runtime API

- Module: fun_random.messenger.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:16Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### fun_random.messenger.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "FunRandomBattleResultsSubFormatter", 
    "absolute_import", 
    "battle_results_formatters", 
    "loot_box_auto_open_subformatters", 
    "registerBattleResultsMessageSubFormatter", 
    "service_channel", 
    "token_quest_subformatters"
  ]
}

### fun_random.messenger.formatters.ARENA_GUI_TYPE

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

### fun_random.messenger.formatters.FunRandomBattleResultsSubFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.BattleResultsFormatter"
  ]
}

### fun_random.messenger.formatters.registerBattleResultsMessageSubFormatter

- Kind: function
- Signature: (arenaGuiType, battleResultsFormatterCls)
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

- fun_random.messenger.formatters.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random.messenger.formatters.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.messenger.formatters.FunRandomBattleResultsSubFormatter — INHERITS → messenger.formatters.service_channel.BattleResultsFormatter (Runtime class __bases__)
- fun_random.messenger.formatters — IMPORTS → fun_random.messenger.formatters.battle_results_formatters (Runtime module namespace reference)
- fun_random.messenger.formatters — IMPORTS → fun_random.messenger.formatters.loot_box_auto_open_subformatters (Runtime module namespace reference)
- fun_random.messenger.formatters — IMPORTS → fun_random.messenger.formatters.service_channel (Runtime module namespace reference)
- fun_random.messenger.formatters — IMPORTS → fun_random.messenger.formatters.token_quest_subformatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:33Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 7 relationships.
