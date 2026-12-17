# last_stand.gui.shared.gui_items.processors.plugins runtime API

- Module: last_stand.gui.shared.gui_items.processors.plugins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### last_stand.gui.shared.gui_items.processors.plugins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CheckArtefact", 
    "SyncValidator", 
    "absolute_import", 
    "makeError", 
    "makeSuccess"
  ]
}

### last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.plugins.SyncValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_validate", 
    "validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.ProcessorPlugin"
  ]
}

### last_stand.gui.shared.gui_items.processors.plugins.SyncValidator._validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.plugins.SyncValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.plugins.SyncValidator.validate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.shared.gui_items.processors.plugins.SyncValidator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.shared.gui_items.processors.plugins.makeError

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand.gui.shared.gui_items.processors.plugins.makeSuccess

- Kind: function
- Signature: (**kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/plugins.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.plugins.CheckArtefact — INHERITS → gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- last_stand.gui.shared.gui_items.processors.plugins.SyncValidator — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.plugins.SyncValidator._validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.plugins.SyncValidator — DECLARES_METHOD → last_stand.gui.shared.gui_items.processors.plugins.SyncValidator.validate (Runtime class dictionary)
- last_stand.gui.shared.gui_items.processors.plugins.SyncValidator — INHERITS → gui.shared.gui_items.processors.plugins.ProcessorPlugin (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.
