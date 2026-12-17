# gui.Scaleform.daapi.view.meta.IngameMenuMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.IngameMenuMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:42Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.IngameMenuMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "IngameMenuMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_removeCounterS", 
    "as_setCounterS", 
    "as_setMenuButtonsLabelsS", 
    "as_setMenuButtonsS", 
    "as_setServerSettingS", 
    "as_setServerStatsS", 
    "as_setVisibilityS", 
    "cancelClick", 
    "helpClick", 
    "onCounterNeedUpdate", 
    "quitBattleClick", 
    "settingsClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_removeCounterS

- Kind: method
- Signature: (self, counters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setCounterS

- Kind: method
- Signature: (self, counters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setMenuButtonsLabelsS

- Kind: method
- Signature: (self, helpLabel, settingsLabel, cancelLabel, quitLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "helpLabel", 
      "settingsLabel", 
      "cancelLabel", 
      "quitLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setMenuButtonsS

- Kind: method
- Signature: (self, buttons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buttons"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setServerSettingS

- Kind: method
- Signature: (self, serverName, tooltipFullData, serverState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "serverName", 
      "tooltipFullData", 
      "serverState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setServerStatsS

- Kind: method
- Signature: (self, stats, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stats", 
      "tooltipType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setVisibilityS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.cancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.helpClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.onCounterNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.quitBattleClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.settingsClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/IngameMenuMeta.py", 
    "first_line": 15, 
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

- gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_removeCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setMenuButtonsLabelsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setMenuButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setServerSettingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setServerStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.as_setVisibilityS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.cancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.helpClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.onCounterNeedUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.quitBattleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta.settingsClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IngameMenuMeta.IngameMenuMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:42Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
