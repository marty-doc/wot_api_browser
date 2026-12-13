# game_params_configs runtime API

- Module: game_params_configs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:22Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### game_params_configs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_registerSchemas", 
    "absolute_import", 
    "armor_flashlight_common", 
    "armor_inspector_common", 
    "commendationsConfigSchema", 
    "getSchemaManager", 
    "hints_common", 
    "init", 
    "oitAvailabilitySchema", 
    "playerSatisfactionSchema", 
    "prefabEffectsAvailabilitySchema", 
    "renewable_subscription_common", 
    "typing", 
    "umgConfigSchema", 
    "umgEventsConfigSchema", 
    "umgMissionsConfigSchema", 
    "vehPlaylistsConfigSchema", 
    "weeklyQuestsSchema"
  ]
}

### game_params_configs._registerSchemas

- Kind: function
- Signature: (schemaManager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game_params_configs.getSchemaManager

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### game_params_configs.init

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

- game_params_configs — IMPORTS → armor_flashlight_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → armor_inspector_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → hints_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → renewable_subscription_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:48Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
