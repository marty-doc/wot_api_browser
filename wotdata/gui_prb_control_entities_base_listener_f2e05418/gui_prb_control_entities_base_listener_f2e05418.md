# gui.prb_control.entities.base.listener runtime API

- Module: gui.prb_control.entities.base.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:52Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IPrbListener", 
    "prbDispatcherProperty", 
    "prbEntityProperty"
  ]
}

### gui.prb_control.entities.base.listener.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.listener.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener"
}

### gui.prb_control.entities.base.listener.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener"
}

### gui.prb_control.entities.base.listener.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.listener.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.listener.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.listener.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.prb_control.entities.base.listener.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.listener.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.listener.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.prb_control.entities.base.listener.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:52Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
