# gui.Scaleform.daapi.view.battle.shared.battle_hint runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.battle_hint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:41Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.battle_hint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BattleHint", 
    "BattleHintComponent", 
    "BattleHintMeta", 
    "BattleHintQueueParams", 
    "DefaultBattleHint", 
    "_logger", 
    "absolute_import", 
    "defaultHintQueueParams", 
    "logging", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
    "gui.Scaleform.daapi.view.meta.BattleHintMeta.BattleHintMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_hint.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_hint.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/battle_hint.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BattleHintComponent__sessionProvider", 
    "_cancelFadeOut", 
    "_hideHint", 
    "_showHint", 
    "cancelFadeOut", 
    "getBattleHintsQueueParams", 
    "hideHint", 
    "onFadeOutFinished", 
    "showHint"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.IBattleHintView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.getBattleHintsQueueParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/component.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_cancelFadeOutS", 
    "as_hideHintS", 
    "as_showHintS", 
    "onFadeOutFinished"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.as_cancelFadeOutS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.as_hideHintS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.as_showHintS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleHintMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_hintClass", 
    "_maxSize", 
    "_name", 
    "_queueClass", 
    "_queueId", 
    "_withFadeOut", 
    "createHint", 
    "createQueue", 
    "queueId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams.createHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "model", 
      "component", 
      "history", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams.createQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams.queueId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams"
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint.DefaultBattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.battle_hint._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent._hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent._showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent.showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintComponent — INHERITS → gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.as_cancelFadeOutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.as_hideHintS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.as_showHintS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta.onFadeOutFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams.createHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams.createQueue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams.queueId (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHintQueueParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint._cancelFadeOut (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint._hideHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint._showHint (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint — INHERITS → gui.Scaleform.daapi.view.meta.BattleHintMeta.BattleHintMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint — INHERITS → gui.battle_control.controllers.battle_hints.component.BattleHintComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_hint.DefaultBattleHint — INHERITS → gui.Scaleform.daapi.view.battle.shared.battle_hint.BattleHint (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.battle_hint — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.battle_hint — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.battle_hint — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:41Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 27 relationships.
