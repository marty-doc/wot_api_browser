# messenger.gui.Scaleform.meta.FAQWindowMeta runtime API

- Module: messenger.gui.Scaleform.meta.FAQWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:52Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.FAQWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "FAQWindowMeta"
  ]
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_appendTextS", 
    "onLinkClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.as_appendTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/FAQWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.onLinkClicked

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/meta/FAQWindowMeta.py", 
    "first_line": 11, 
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

- messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView — DECLARES_METHOD → messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.as_appendTextS (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta — DECLARES_METHOD → messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta.onLinkClicked (Runtime class dictionary)
- messenger.gui.Scaleform.meta.FAQWindowMeta.FAQWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:52Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
