# gui.mods runtime API

- Module: gui.mods
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:29Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.mods

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "ResMgr", 
    "_MOD_NAME_POSTFIX", 
    "_callModMethod", 
    "_findValidMODs", 
    "_isValidMOD", 
    "_mods", 
    "fini", 
    "forEach", 
    "importlib", 
    "init", 
    "mod_m_auto_repair", 
    "mod_m_destruction_markers", 
    "mod_m_tank_visual_minimal", 
    "mod_m_team_alive_filter", 
    "mod_m_team_sphere_with_marker", 
    "mod_m_vegetation_cleaner", 
    "mod_mring_xray50m", 
    "mod_msixth_sense_10_seconds", 
    "mod_target_lock_v2_3", 
    "mod_tcpserver_optimized", 
    "sendEvent", 
    "string"
  ]
}

### gui.mods.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.mods.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods._MOD_NAME_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.mods._callModMethod

- Kind: function
- Signature: (mod, methodName, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods._findValidMODs

- Kind: function
- Signature: (path=, package=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods._isValidMOD

- Kind: function
- Signature: (scriptName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.forEach

- Kind: function
- Signature: (function, sequence)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.mods.sendEvent

- Kind: function
- Signature: (eventName, *args, **kwargs)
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

- gui.mods — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_m_auto_repair (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_m_destruction_markers (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_m_tank_visual_minimal (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_m_team_alive_filter (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_m_team_sphere_with_marker (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_m_vegetation_cleaner (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_mring_xray50m (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_msixth_sense_10_seconds (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_target_lock_v2_3 (Runtime module namespace reference)
- gui.mods — IMPORTS → gui.mods.mod_tcpserver_optimized (Runtime module namespace reference)
- gui.mods — IMPORTS → importlib (Runtime module namespace reference)
- gui.mods — IMPORTS → string (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:29Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
