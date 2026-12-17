# festivity.dummy.df_factory runtime API

- Module: festivity.dummy.df_factory
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:43Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### festivity.dummy.df_factory

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DummyCommandsProcessor", 
    "DummyController", 
    "DummyFactory", 
    "DummyRequester", 
    "IFestivityFactory", 
    "absolute_import"
  ]
}

### festivity.dummy.df_factory.DummyCommandsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

### festivity.dummy.df_factory.DummyController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### festivity.dummy.df_factory.DummyController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.DummyController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/dummy/df_controller.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_factory.DummyFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "skeletons.festivity_factory.IFestivityFactory"
  ]
}

### festivity.dummy.df_factory.DummyFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.DummyFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/dummy/df_factory.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_factory.DummyFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.DummyFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/dummy/df_factory.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_factory.DummyFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.DummyFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/festivity/dummy/df_factory.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_factory.DummyRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "dataKey"
  ], 
  "bases": [
    "festivity.base.BaseFestivityRequester"
  ]
}

### festivity.dummy.df_factory.IFestivityFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### festivity.dummy.df_factory.IFestivityFactory.getController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_factory.IFestivityFactory.getProcessor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### festivity.dummy.df_factory.IFestivityFactory.getRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "festivity.dummy.df_factory.IFestivityFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/festivity_factory.py", 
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

- festivity.dummy.df_factory.DummyCommandsProcessor — INHERITS → festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- festivity.dummy.df_factory.DummyController — DECLARES_METHOD → festivity.dummy.df_factory.DummyController.isEnabled (Runtime class dictionary)
- festivity.dummy.df_factory.DummyController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- festivity.dummy.df_factory.DummyFactory — DECLARES_METHOD → festivity.dummy.df_factory.DummyFactory.getController (Runtime class dictionary)
- festivity.dummy.df_factory.DummyFactory — DECLARES_METHOD → festivity.dummy.df_factory.DummyFactory.getProcessor (Runtime class dictionary)
- festivity.dummy.df_factory.DummyFactory — DECLARES_METHOD → festivity.dummy.df_factory.DummyFactory.getRequester (Runtime class dictionary)
- festivity.dummy.df_factory.DummyFactory — INHERITS → skeletons.festivity_factory.IFestivityFactory (Runtime class __bases__)
- festivity.dummy.df_factory.DummyRequester — INHERITS → festivity.base.BaseFestivityRequester (Runtime class __bases__)
- festivity.dummy.df_factory.IFestivityFactory — DECLARES_METHOD → festivity.dummy.df_factory.IFestivityFactory.getController (Runtime class dictionary)
- festivity.dummy.df_factory.IFestivityFactory — DECLARES_METHOD → festivity.dummy.df_factory.IFestivityFactory.getProcessor (Runtime class dictionary)
- festivity.dummy.df_factory.IFestivityFactory — DECLARES_METHOD → festivity.dummy.df_factory.IFestivityFactory.getRequester (Runtime class dictionary)
- festivity.dummy.df_factory.IFestivityFactory — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:43Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 12 relationships.
