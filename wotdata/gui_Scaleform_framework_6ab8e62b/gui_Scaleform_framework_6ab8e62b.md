# gui.Scaleform.framework runtime API

- Module: gui.Scaleform.framework
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:55Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.Scaleform.framework

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "COMMON_VIEW_ALIAS", 
    "ComponentSettings", 
    "ContainerSettings", 
    "GroupedViewSettings", 
    "ScopeControllers", 
    "ScopeTemplates", 
    "UIFrameworkImpl", 
    "ViewSettings", 
    "WaitingView", 
    "WindowLayer", 
    "absolute_import", 
    "application", 
    "entities", 
    "getSwfExtensionUrl", 
    "gui", 
    "managers", 
    "namedtuple", 
    "package_layout", 
    "settings", 
    "tooltip_mgr", 
    "ui_logging_manager", 
    "view_events_listener", 
    "view_overrider"
  ]
}

### gui.Scaleform.framework.COMMON_VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BATTLE", 
    "CURSOR", 
    "LOBBY", 
    "LOGIN", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.ComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.ContainerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ContainerSettings"
  ]
}

### gui.Scaleform.framework.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.framework.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.UIFrameworkImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GUI_IMPL", 
    "SCALEFORM", 
    "UNDEFINED", 
    "WULF_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.framework.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.framework.WindowLayer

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

### gui.Scaleform.framework.getSwfExtensionUrl

- Kind: function
- Signature: (extension, swf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extension", 
      "swf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.framework.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.framework.COMMON_VIEW_ALIAS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.ContainerSettings — INHERITS → gui.Scaleform.framework.ContainerSettings (Runtime class __bases__)
- gui.Scaleform.framework.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.framework.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.framework.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.framework.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.framework.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.framework.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.framework.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.UIFrameworkImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.framework.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.framework.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.framework — IMPORTS → gui (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.ScopeControllers (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.WaitingView (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.application (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.entities (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.managers (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.package_layout (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.settings (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.tooltip_mgr (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.ui_logging_manager (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.view_events_listener (Runtime module namespace reference)
- gui.Scaleform.framework — IMPORTS → gui.Scaleform.framework.view_overrider (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:55Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 23 relationships.
