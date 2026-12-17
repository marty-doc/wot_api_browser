# gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:37:59Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "ClanPersonalInvitesWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setActualInvitesTextS", 
    "as_showWaitingAnimationS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_setActualInvitesTextS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanPersonalInvitesWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_showWaitingAnimationS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ClanPersonalInvitesWindowMeta.py", 
    "first_line": 16, 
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

- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_setActualInvitesTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta.as_showWaitingAnimationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ClanPersonalInvitesWindowMeta.ClanPersonalInvitesWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:37:59Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
