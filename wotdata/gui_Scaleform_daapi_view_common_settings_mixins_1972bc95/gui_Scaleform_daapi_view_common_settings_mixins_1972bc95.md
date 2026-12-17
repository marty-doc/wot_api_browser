# gui.Scaleform.daapi.view.common.settings.mixins runtime API

- Module: gui.Scaleform.daapi.view.common.settings.mixins
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:42Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.common.settings.mixins

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LayerVisibilityMixin", 
    "WindowLayer", 
    "_LAYERS", 
    "absolute_import", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/mixins.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/common/settings/mixins.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.common.settings.mixins.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin — DECLARES_METHOD → gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.settings.mixins.LayerVisibilityMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.mixins.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.settings.mixins — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:42Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
