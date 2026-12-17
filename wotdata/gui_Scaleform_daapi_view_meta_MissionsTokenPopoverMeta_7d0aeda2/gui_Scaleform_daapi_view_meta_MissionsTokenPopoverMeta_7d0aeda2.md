# gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:00Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MissionsTokenPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setListDataProviderS", 
    "as_setStaticDataS", 
    "onBuyBtnClick", 
    "onQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setListDataProviderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsTokenPopoverMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setStaticDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsTokenPopoverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onBuyBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsTokenPopoverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onQuestClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsTokenPopoverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setListDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onBuyBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:00Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
