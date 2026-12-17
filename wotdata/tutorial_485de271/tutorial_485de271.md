# tutorial runtime API

- Module: tutorial
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:41Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### tutorial

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ITutorialLoader", 
    "absolute_import", 
    "cache", 
    "control", 
    "core", 
    "data", 
    "doc_loader", 
    "getTutorialConfig", 
    "gui", 
    "hints_manager", 
    "loader", 
    "logger", 
    "settings"
  ]
}

### tutorial.ITutorialLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fini", 
    "gui", 
    "hintsManager", 
    "init", 
    "isRunning", 
    "isTutorialStopped", 
    "refuse", 
    "run", 
    "stop", 
    "tutorial", 
    "tutorialID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.ITutorialLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.ITutorialLoader.gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

### tutorial.ITutorialLoader.hintsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

### tutorial.ITutorialLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.ITutorialLoader.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

### tutorial.ITutorialLoader.isTutorialStopped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.ITutorialLoader.refuse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.ITutorialLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.ITutorialLoader.run

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.ITutorialLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsID", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.ITutorialLoader.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.ITutorialLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "restore"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/tutorial.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.ITutorialLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

### tutorial.ITutorialLoader.tutorialID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.ITutorialLoader"
}

### tutorial.getTutorialConfig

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/__init__.py", 
    "first_line": 6, 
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

- tutorial.ITutorialLoader — DECLARES_METHOD → tutorial.ITutorialLoader.fini (Runtime class dictionary)
- tutorial.ITutorialLoader — DECLARES_METHOD → tutorial.ITutorialLoader.init (Runtime class dictionary)
- tutorial.ITutorialLoader — DECLARES_METHOD → tutorial.ITutorialLoader.isTutorialStopped (Runtime class dictionary)
- tutorial.ITutorialLoader — DECLARES_METHOD → tutorial.ITutorialLoader.refuse (Runtime class dictionary)
- tutorial.ITutorialLoader — DECLARES_METHOD → tutorial.ITutorialLoader.run (Runtime class dictionary)
- tutorial.ITutorialLoader — DECLARES_METHOD → tutorial.ITutorialLoader.stop (Runtime class dictionary)
- tutorial.ITutorialLoader — DECLARES_PROPERTY → tutorial.ITutorialLoader.gui (Runtime property descriptor)
- tutorial.ITutorialLoader — DECLARES_PROPERTY → tutorial.ITutorialLoader.hintsManager (Runtime property descriptor)
- tutorial.ITutorialLoader — DECLARES_PROPERTY → tutorial.ITutorialLoader.isRunning (Runtime property descriptor)
- tutorial.ITutorialLoader — DECLARES_PROPERTY → tutorial.ITutorialLoader.tutorial (Runtime property descriptor)
- tutorial.ITutorialLoader — DECLARES_PROPERTY → tutorial.ITutorialLoader.tutorialID (Runtime property descriptor)
- tutorial.ITutorialLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial — IMPORTS → tutorial.cache (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.control (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.core (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.data (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.doc_loader (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.gui (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.hints_manager (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.loader (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.logger (Runtime module namespace reference)
- tutorial — IMPORTS → tutorial.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:41Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 22 relationships.
