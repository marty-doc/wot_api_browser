# messenger.gui.Scaleform.meta.GroupDeleteViewMeta runtime API

- Module: messenger.gui.Scaleform.meta.GroupDeleteViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:53Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BaseContactView", 
    "GroupDeleteViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultInitData", 
    "_getInitDataObject", 
    "_populate", 
    "onCancel"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta"
  ]
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getDefaultInitData

- Kind: method
- Signature: (self, mainLbl, btOkLbl, btnCancelLbl, btOkTooltip, btnCancelTooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "mainLbl", 
      "btOkLbl", 
      "btnCancelLbl", 
      "btOkTooltip", 
      "btnCancelTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/BaseContactView.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getInitDataObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/BaseContactView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/BaseContactView.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView.onCancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/gui/Scaleform/view/lobby/BaseContactView.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.gui.Scaleform.meta.GroupDeleteViewMeta.GroupDeleteViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getDefaultInitData (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView — DECLARES_METHOD → messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView.onCancel (Runtime class dictionary)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.BaseContactView — INHERITS → messenger.gui.Scaleform.meta.BaseContactViewMeta.BaseContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.meta.GroupDeleteViewMeta.GroupDeleteViewMeta — INHERITS → messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:53Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
