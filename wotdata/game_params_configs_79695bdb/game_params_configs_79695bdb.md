# game_params_configs runtime API

- Module: game_params_configs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:42Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### game_params_configs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "schemaManager"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/game_params_configs.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_configs.getSchemaManager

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
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_configs.init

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
    "filename": "scripts/client/game_params_configs.py", 
    "first_line": 26, 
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

- game_params_configs — IMPORTS → armor_flashlight_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → armor_inspector_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → hints_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → renewable_subscription_common (Runtime module namespace reference)
- game_params_configs — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:42Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
