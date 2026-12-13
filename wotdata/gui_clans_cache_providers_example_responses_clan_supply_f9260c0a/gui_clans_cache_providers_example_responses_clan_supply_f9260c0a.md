# gui.clans.cache_providers.example_responses.clan_supply runtime API

- Module: gui.clans.cache_providers.example_responses.clan_supply
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:44Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### gui.clans.cache_providers.example_responses.clan_supply

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DataNames", 
    "EXAMPLE_DATA", 
    "time_utils"
  ]
}

### gui.clans.cache_providers.example_responses.clan_supply.DataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION_PROGRESS", 
    "PROGRESSION_SETTINGS", 
    "QUESTS_INFO", 
    "QUESTS_INFO_POST"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.clans.cache_providers.example_responses.clan_supply.DataNames — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.clans.cache_providers.example_responses.clan_supply — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:37Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
- 2026-12-13T12:19:44Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
