# gui.impl.pub.view_impl_helpers runtime API

- Module: gui.impl.pub.view_impl_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:16Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.pub.view_impl_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "SoftException", 
    "ToolTipWindow", 
    "_logger", 
    "absolute_import", 
    "createBackportContextMenuWindow", 
    "createParamTooltipWindow", 
    "createWulfTooltipWindow", 
    "dependency", 
    "json", 
    "logging", 
    "typing"
  ]
}

### gui.impl.pub.view_impl_helpers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.pub.view_impl_helpers.ToolTipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.pub.view_impl_helpers.ToolTipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl_helpers.ToolTipWindow"
}

### gui.impl.pub.view_impl_helpers.ToolTipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.pub.view_impl_helpers.ToolTipWindow"
}

### gui.impl.pub.view_impl_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.pub.view_impl_helpers.createBackportContextMenuWindow

- Kind: function
- Signature: (event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.pub.view_impl_helpers.createParamTooltipWindow

- Kind: function
- Signature: (event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.pub.view_impl_helpers.createWulfTooltipWindow

- Kind: function
- Signature: (event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.pub.view_impl_helpers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.pub.view_impl_helpers.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.view_impl_helpers.ToolTipWindow._onReady (Runtime class dictionary)
- gui.impl.pub.view_impl_helpers.ToolTipWindow — DECLARES_METHOD → gui.impl.pub.view_impl_helpers.ToolTipWindow.move (Runtime class dictionary)
- gui.impl.pub.view_impl_helpers.ToolTipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.pub.view_impl_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.pub.view_impl_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers — IMPORTS → json (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.pub.view_impl_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:16Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 9 relationships.
