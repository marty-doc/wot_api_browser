# skeletons.gui.platform.controller runtime API

- Module: skeletons.gui.platform.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:29Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### skeletons.gui.platform.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IPlatformRequestController"
  ]
}

### skeletons.gui.platform.controller.IPlatformRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fini", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.platform.controller.IPlatformRequestController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.controller.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.platform.controller.IPlatformRequestController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.platform.controller.IPlatformRequestController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/controller.py", 
    "first_line": 2, 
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

- skeletons.gui.platform.controller.IPlatformRequestController — DECLARES_METHOD → skeletons.gui.platform.controller.IPlatformRequestController.fini (Runtime class dictionary)
- skeletons.gui.platform.controller.IPlatformRequestController — DECLARES_METHOD → skeletons.gui.platform.controller.IPlatformRequestController.init (Runtime class dictionary)
- skeletons.gui.platform.controller.IPlatformRequestController — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:29Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
