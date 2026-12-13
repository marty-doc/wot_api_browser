# gui.impl.gen.resources runtime API

- Module: gui.impl.gen.resources
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:40Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.impl.gen.resources

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GuiApplication", 
    "R"
  ]
}

### gui.impl.gen.resources.GuiApplication

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_GuiApplication__instance", 
    "_setServerTimeCallback", 
    "destroy", 
    "formatters", 
    "getInstance", 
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

### gui.impl.gen.resources.GuiApplication._setServerTimeCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.getInstance

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

### gui.impl.gen.resources.GuiApplication.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.resources.GuiApplication"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.gen.resources.GuiApplication — DECLARES_METHOD → gui.impl.gen.resources.GuiApplication._setServerTimeCallback (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication — DECLARES_METHOD → gui.impl.gen.resources.GuiApplication.destroy (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication — DECLARES_METHOD → gui.impl.gen.resources.GuiApplication.getInstance (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication — DECLARES_METHOD → gui.impl.gen.resources.GuiApplication.init (Runtime class dictionary)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.formatters (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.layoutManager (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.resourceManager (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.scale (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.systemLocale (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.tutorial (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.uiLogger (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — DECLARES_PROPERTY → gui.impl.gen.resources.GuiApplication.windowsManager (Runtime property descriptor)
- gui.impl.gen.resources.GuiApplication — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:41Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
