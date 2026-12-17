# fun_random.gui.feature.models.custom_shells runtime API

- Module: fun_random.gui.feature.models.custom_shells
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:22Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### fun_random.gui.feature.models.custom_shells

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FunCustomShell", 
    "FunCustomShellSlot", 
    "absolute_import", 
    "typing", 
    "vehicles"
  ]
}

### fun_random.gui.feature.models.custom_shells.FunCustomShell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromCustomShellConfig", 
    "fromShellItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.custom_shells.FunCustomShell.fromCustomShellConfig

- Kind: method
- Signature: (cls, shellConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShell", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "shellConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_shells.FunCustomShell.fromShellItem

- Kind: method
- Signature: (cls, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "command", 
    "fromCustomLayoutConfig", 
    "fromShellItem", 
    "imageNameOverride", 
    "originalIndex", 
    "shell", 
    "tooltipOverride"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.command

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromCustomLayoutConfig

- Kind: method
- Signature: (cls, customShellsConfig, layoutConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "customShellsConfig", 
      "layoutConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromShellItem

- Kind: method
- Signature: (cls, customShellsConfig, layoutConfig, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "customShellsConfig", 
      "layoutConfig", 
      "shell"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/models/custom_shells.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.imageNameOverride

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.originalIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.shell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

### fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.tooltipOverride

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.feature.models.custom_shells.FunCustomShellSlot"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_METHOD → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromCustomLayoutConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_METHOD → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.fromShellItem (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.command (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.imageNameOverride (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.originalIndex (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.shell (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — DECLARES_PROPERTY → fun_random.gui.feature.models.custom_shells.FunCustomShellSlot.tooltipOverride (Runtime property descriptor)
- fun_random.gui.feature.models.custom_shells.FunCustomShellSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_shells.FunCustomShell — DECLARES_METHOD → fun_random.gui.feature.models.custom_shells.FunCustomShell.fromCustomShellConfig (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShell — DECLARES_METHOD → fun_random.gui.feature.models.custom_shells.FunCustomShell.fromShellItem (Runtime class dictionary)
- fun_random.gui.feature.models.custom_shells.FunCustomShell — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.feature.models.custom_shells — IMPORTS → items.vehicles (Runtime module namespace reference)
- fun_random.gui.feature.models.custom_shells — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:22Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.
