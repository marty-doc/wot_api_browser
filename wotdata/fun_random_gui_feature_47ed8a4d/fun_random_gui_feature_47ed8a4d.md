# fun_random.gui.feature runtime API

- Module: fun_random.gui.feature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:51Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### fun_random.gui.feature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "absolute_import", 
    "configs", 
    "fun_constants", 
    "fun_sounds", 
    "initConfigurationsCache", 
    "models", 
    "registerFunRandomFeature", 
    "registerFunRandomSubModes", 
    "sub_modes", 
    "sub_systems", 
    "util"
  ]
}

### fun_random.gui.feature.initConfigurationsCache

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.registerFunRandomFeature

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.feature.registerFunRandomSubModes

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

- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.configs (Runtime module namespace reference)
- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.fun_constants (Runtime module namespace reference)
- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.fun_sounds (Runtime module namespace reference)
- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.models (Runtime module namespace reference)
- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.sub_modes (Runtime module namespace reference)
- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.sub_systems (Runtime module namespace reference)
- fun_random.gui.feature — IMPORTS → fun_random.gui.feature.util (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:04Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 7 relationships.
