# server_side_replay.gui.shared.event_dispatcher runtime API

- Module: server_side_replay.gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:14Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### server_side_replay.gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "GuiImplViewLoadParams", 
    "IGuiLoader", 
    "R", 
    "ScopeTemplates", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "showReplays"
  ]
}

### server_side_replay.gui.shared.event_dispatcher.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_GuiImplViewLoadParams__scope", 
    "_GuiImplViewLoadParams__viewClass", 
    "scope", 
    "uiImpl", 
    "viewClass"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams.scope

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams"
}

### server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams"
}

### server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams.viewClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "server_side_replay.gui.shared.event_dispatcher.IGuiLoader"
}

### server_side_replay.gui.shared.event_dispatcher.showReplays

- Kind: function
- Signature: (location=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "location"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "server_side_replay/scripts/client/server_side_replay/gui/shared/event_dispatcher.py", 
    "first_line": 12, 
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

- server_side_replay.gui.shared.event_dispatcher.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams.scope (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams.uiImpl (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams.viewClass (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.GuiImplViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → server_side_replay.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- server_side_replay.gui.shared.event_dispatcher.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- server_side_replay.gui.shared.event_dispatcher — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- server_side_replay.gui.shared.event_dispatcher — IMPORTS → gui.shared.events (Runtime module namespace reference)
- server_side_replay.gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:14Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 20 relationships.
