# gui.app_loader runtime API

- Module: gui.app_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:40Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.app_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "app_getter", 
    "decorators", 
    "def_battle", 
    "def_lobby", 
    "getAppLoaderConfig", 
    "loader", 
    "observers", 
    "settings", 
    "sf_battle", 
    "sf_lobby", 
    "spaces"
  ]
}

### gui.app_loader.app_getter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.app_loader.def_battle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.app_loader.def_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "appLoader"
  ], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.app_loader.getAppLoaderConfig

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/app_loader/__init__.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.app_loader.sf_battle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

### gui.app_loader.sf_lobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.app_loader.decorators.app_getter"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.app_loader.app_getter — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.app_loader.def_battle — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.app_loader.def_lobby — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.app_loader.sf_battle — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.app_loader.sf_lobby — INHERITS → gui.app_loader.decorators.app_getter (Runtime class __bases__)
- gui.app_loader — IMPORTS → gui.app_loader.decorators (Runtime module namespace reference)
- gui.app_loader — IMPORTS → gui.app_loader.loader (Runtime module namespace reference)
- gui.app_loader — IMPORTS → gui.app_loader.observers (Runtime module namespace reference)
- gui.app_loader — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)
- gui.app_loader — IMPORTS → gui.app_loader.spaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:40Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 10 relationships.
