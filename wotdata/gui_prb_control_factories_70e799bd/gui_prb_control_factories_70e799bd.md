# gui.prb_control.factories runtime API

- Module: gui.prb_control.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:54Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.prb_control.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ControlFactory", 
    "ControlFactoryComposite", 
    "LegacyFactory", 
    "PreQueueFactory", 
    "UnitFactory", 
    "composite"
  ]
}

### gui.prb_control.factories.ControlFactoryComposite

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "createEntity", 
    "createEntry", 
    "createEntryByAction", 
    "createLeaveCtx", 
    "createStateEntity", 
    "get"
  ], 
  "bases": [
    "gui.prb_control.factories.ControlFactory.ControlFactory"
  ]
}

### gui.prb_control.factories.ControlFactoryComposite.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.ControlFactoryComposite.createEntity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.ControlFactoryComposite.createEntry

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.ControlFactoryComposite.createEntryByAction

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.ControlFactoryComposite.createLeaveCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "flags", 
      "entityType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.ControlFactoryComposite.createStateEntity

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.factories.ControlFactoryComposite.get

- Kind: method
- Signature: (self, ctrlType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.factories.ControlFactoryComposite", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/factories/composite.py", 
    "first_line": 43, 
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

- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.clear (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.createEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.createEntry (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.createEntryByAction (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.createLeaveCtx (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.createStateEntity (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — DECLARES_METHOD → gui.prb_control.factories.ControlFactoryComposite.get (Runtime class dictionary)
- gui.prb_control.factories.ControlFactoryComposite — INHERITS → gui.prb_control.factories.ControlFactory.ControlFactory (Runtime class __bases__)
- gui.prb_control.factories — IMPORTS → gui.prb_control.factories.ControlFactory (Runtime module namespace reference)
- gui.prb_control.factories — IMPORTS → gui.prb_control.factories.LegacyFactory (Runtime module namespace reference)
- gui.prb_control.factories — IMPORTS → gui.prb_control.factories.PreQueueFactory (Runtime module namespace reference)
- gui.prb_control.factories — IMPORTS → gui.prb_control.factories.UnitFactory (Runtime module namespace reference)
- gui.prb_control.factories — IMPORTS → gui.prb_control.factories.composite (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:54Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 13 relationships.
