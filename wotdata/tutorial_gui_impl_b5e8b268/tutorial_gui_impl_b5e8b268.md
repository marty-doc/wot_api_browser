# tutorial.gui.impl runtime API

- Module: tutorial.gui.impl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:02Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### tutorial.gui.impl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "WulfGuiImpl", 
    "absolute_import", 
    "effects", 
    "gui_impl"
  ]
}

### tutorial.gui.impl.WulfGuiImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FORCE_PROXIED_TRIGGERS", 
    "_PROXIED_TRIGGERS", 
    "_SUPPORTED_EFFECTS", 
    "_SUPPORTED_TRIGGERS", 
    "_WulfGuiImpl__onComponentDisposed", 
    "_WulfGuiImpl__onComponentFound", 
    "_WulfGuiImpl__onEffectCompleted", 
    "_WulfGuiImpl__onTriggerActivated", 
    "clear", 
    "fini", 
    "hideEffect", 
    "isInited", 
    "setCriteria", 
    "setDescriptions", 
    "setSystemEnabled", 
    "setTriggers", 
    "setViewCriteria", 
    "showEffect", 
    "supportedViewTypes"
  ], 
  "bases": [
    "tutorial.gui.IGuiImpl"
  ]
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentFound

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.hideEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.isInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.setCriteria

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.setDescriptions

- Kind: method
- Signature: (self, descriptions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.setSystemEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.setTriggers

- Kind: method
- Signature: (self, componentID, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.setViewCriteria

- Kind: method
- Signature: (self, componentID, viewUniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.showEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

### tutorial.gui.impl.WulfGuiImpl.supportedViewTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.gui.impl.WulfGuiImpl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentDisposed (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onComponentFound (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onEffectCompleted (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl._WulfGuiImpl__onTriggerActivated (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.clear (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.fini (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.hideEffect (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.isInited (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setCriteria (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setDescriptions (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setSystemEnabled (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setTriggers (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.setViewCriteria (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.showEffect (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — DECLARES_METHOD → tutorial.gui.impl.WulfGuiImpl.supportedViewTypes (Runtime class dictionary)
- tutorial.gui.impl.WulfGuiImpl — INHERITS → tutorial.gui.IGuiImpl (Runtime class __bases__)
- tutorial.gui.impl — IMPORTS → tutorial.gui.impl.effects (Runtime module namespace reference)
- tutorial.gui.impl — IMPORTS → tutorial.gui.impl.gui_impl (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:02Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 18 relationships.
