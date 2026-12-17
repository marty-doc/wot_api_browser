# gui.impl.lobby.vehicle_hub.sub_presenters.armor.config runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.armor.config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIG_PATH", 
    "ResMgr", 
    "absolute_import", 
    "configSchema", 
    "getConfig", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.getConfig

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
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/__init__.py", 
    "first_line": 15, 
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

- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config — IMPORTS → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config — IMPORTS → gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config — IMPORTS → section2dict (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:50Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 5 relationships.
