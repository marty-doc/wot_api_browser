# frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta runtime API

- Module: frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:01Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FrontlineFullStatsMeta", 
    "StatsBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_initializeTextS", 
    "as_setGeneralBonusS", 
    "as_setIsInteractiveS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta.as_initializeTextS

- Kind: method
- Signature: (self, myLaneText, allLanesText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "myLaneText", 
      "allLanesText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineFullStatsMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta.as_setGeneralBonusS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineFullStatsMeta.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta.as_setIsInteractiveS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/Scaleform/daapi/view/meta/FrontlineFullStatsMeta.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_StatsBase__handleHideCursor", 
    "_StatsBase__handleShowCursor", 
    "_dispose", 
    "_onToggleVisibility", 
    "_populate", 
    "acceptSquad", 
    "addToSquad", 
    "hasTabs", 
    "onToggleVisibility", 
    "sessionProvider"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StatsBaseMeta.StatsBaseMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._StatsBase__handleHideCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._StatsBase__handleShowCursor

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._onToggleVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.acceptSquad

- Kind: method
- Signature: (self, sessionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sessionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.addToSquad

- Kind: method
- Signature: (self, sessionID, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sessionID", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.hasTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase"
}

### frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.onToggleVisibility

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/base_stats.py", 
    "first_line": 28, 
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

- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta.as_initializeTextS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta.as_setGeneralBonusS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta.as_setIsInteractiveS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.FrontlineFullStatsMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.base_stats.StatsBase (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._StatsBase__handleHideCursor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._StatsBase__handleShowCursor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._onToggleVisibility (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.acceptSquad (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.addToSquad (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.onToggleVisibility (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase.hasTabs (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.meta.FrontlineFullStatsMeta.StatsBase — INHERITS → gui.Scaleform.daapi.view.meta.StatsBaseMeta.StatsBaseMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:01Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
