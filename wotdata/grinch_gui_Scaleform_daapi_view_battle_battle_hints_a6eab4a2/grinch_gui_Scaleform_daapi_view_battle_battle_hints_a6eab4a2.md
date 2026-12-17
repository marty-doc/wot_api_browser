# grinch.gui.Scaleform.daapi.view.battle.battle_hints runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.battle_hints
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:36Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.battle_hints

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleHint", 
    "BattleHintComponent", 
    "BattleHintsQueue", 
    "GrinchBattleHint", 
    "GrinchBattleHintComponent", 
    "GrinchBattleHintsQueue", 
    "GrinchHudComponent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "time", 
    "typing"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_component", 
    "_enqueueTime", 
    "_getLastDisplayTime", 
    "_history", 
    "_isOnCooldown", 
    "_maxPriorityOffset", 
    "_model", 
    "_params", 
    "_playSound", 
    "_startDisplayTime", 
    "canBeShown", 
    "cancelFadeOut", 
    "enqueued", 
    "getPriority", 
    "hide", 
    "isOutdated", 
    "minDisplayTimeLeft", 
    "minShowTime", 
    "model", 
    "params", 
    "setMaxPriority", 
    "show", 
    "showTime", 
    "unique", 
    "uniqueName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._getLastDisplayTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._isOnCooldown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.enqueued

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.getPriority

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.isOutdated

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minDisplayTimeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minShowTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.setMaxPriority

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.showTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.unique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent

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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.getBattleHintsQueueParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.showHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent", 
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

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_delayerId", 
    "_displayed", 
    "_enabled", 
    "_fadeOutCallbackId", 
    "_hide", 
    "_logger", 
    "_maxSize", 
    "_onWaitingFadeOutTimeout", 
    "_queue", 
    "_restartDelayer", 
    "_selectNextHint", 
    "_show", 
    "_showNextHint", 
    "_startWaitingFadeOut", 
    "_stopDelayer", 
    "_stopWaitingFadeOut", 
    "_waitingForFadeOut", 
    "_withFadeOut", 
    "add", 
    "destroy", 
    "hide", 
    "ifEnabled", 
    "onFadeOutFinished", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withFadeOut"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._onWaitingFadeOutTimeout

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._restartDelayer

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delay"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._selectNextHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._show

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._showNextHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._startWaitingFadeOut

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopDelayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopWaitingFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._waitingForFadeOut

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.add

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hint", 
      "immediately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.remove

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "<decorator-gen>", 
    "first_line": 1, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPriority", 
    "show"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.queues.BattleHint"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.getPriority

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_hideHint", 
    "_showHint", 
    "getAlias"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.component.BattleHintComponent", 
    "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._showHint

- Kind: method
- Signature: (self, model, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "destroy"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/battle_hints.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GRINCH_HUD_R", 
    "gui", 
    "hud"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent.hud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.battle_hints._logger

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
      "type": "logging.RootLogger"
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

- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._cancelFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent._showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.cancelFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.getBattleHintsQueueParams (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.onFadeOutFinished (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent.showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintComponent — INHERITS → gui.battle_control.controllers.battle_hints.component.IBattleHintView (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._hide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._onWaitingFadeOutTimeout (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._restartDelayer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._selectNextHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._showNextHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._startWaitingFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopDelayer (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._stopWaitingFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.add (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.hide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.ifEnabled (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.onFadeOutFinished (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue.remove (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue._waitingForFadeOut (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHintsQueue — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._getLastDisplayTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._isOnCooldown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint._playSound (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.canBeShown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.cancelFadeOut (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.enqueued (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.getPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.hide (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.isOutdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.setMaxPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minDisplayTimeLeft (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.minShowTime (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.model (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.params (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.showTime (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.unique (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint.uniqueName (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.BattleHint — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent._showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent.getAlias (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent — INHERITS → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintComponent — INHERITS → gui.battle_control.controllers.battle_hints.component.BattleHintComponent (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue.destroy (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHintsQueue — INHERITS → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.getPriority (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint.show (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchBattleHint — INHERITS → gui.battle_control.controllers.battle_hints.queues.BattleHint (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent.hud (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints.GrinchHudComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints — IMPORTS → time (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.battle_hints — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:36Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 61 relationships.
