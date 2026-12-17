# gui.battle_control.controllers.battle_hints.queues runtime API

- Module: gui.battle_control.controllers.battle_hints.queues
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:06Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.battle_hints.queues

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "BattleHint", 
    "BattleHintQueueParams", 
    "BattleHintsQueue", 
    "BattleHintsQueuesMgr", 
    "BigWorld", 
    "DEFAULT_LOGGER_NAME", 
    "HIDE_ANIMATION_TIMEOUT", 
    "HIGHEST_PRIORITY", 
    "LOG_WARNING", 
    "QUEUE_HINTS_MAX_SIZE", 
    "SoundGroups", 
    "_hintLogger", 
    "_mgrLogger", 
    "absolute_import", 
    "condition", 
    "g_playerEvents", 
    "getLogger", 
    "getWithContext", 
    "partial", 
    "safeCancelCallback", 
    "time", 
    "typing", 
    "viewvalues"
  ]
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint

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

### gui.battle_control.controllers.battle_hints.queues.BattleHint._getLastDisplayTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint._isOnCooldown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint._playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.canBeShown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.cancelFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.enqueued

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.getPriority

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.isOutdated

- Kind: method
- Signature: (self, currentTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.minDisplayTimeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint.minShowTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint.params

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint.setMaxPriority

- Kind: method
- Signature: (self, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.show

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHint.showTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint.unique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHint.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHint"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams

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

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createHint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.queueId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue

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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._onWaitingFadeOutTimeout

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._restartDelayer

- Kind: method
- Signature: (self, delay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._selectNextHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._show

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._showNextHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._startWaitingFadeOut

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopDelayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopWaitingFadeOut

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._waitingForFadeOut

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue"
}

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.add

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.hide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.onFadeOutFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.remove

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue", 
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_enabled", 
    "_queues", 
    "destroy", 
    "get", 
    "ifEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/queues.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.get

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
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

### gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.ifEnabled

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr", 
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

### gui.battle_control.controllers.battle_hints.queues.DEFAULT_LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.battle_hints.queues.HIDE_ANIMATION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.battle_hints.queues.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.controllers.battle_hints.queues.QUEUE_HINTS_MAX_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.controllers.battle_hints.queues._hintLogger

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

### gui.battle_control.controllers.battle_hints.queues._mgrLogger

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

### gui.battle_control.controllers.battle_hints.queues.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "attributeName", 
      "logFunc", 
      "logStack"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.queues.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.battle_control.controllers.battle_hints.queues.getLogger

- Kind: function
- Signature: (*names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/battle_hints/common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.queues.getWithContext

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "loggerName", 
      "instance"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/log/adapters.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_control.controllers.battle_hints.queues.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.battle_hints.queues.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callbackID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.battle_hints.queues.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.createQueue (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams.queueId (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHintQueueParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.get (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueuesMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._hide (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._onWaitingFadeOutTimeout (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._restartDelayer (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._selectNextHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._show (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._showNextHint (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._startWaitingFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopDelayer (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._stopWaitingFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.add (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.destroy (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.hide (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.ifEnabled (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.onFadeOutFinished (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue.remove (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue._waitingForFadeOut (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHintsQueue — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint._getLastDisplayTime (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint._isOnCooldown (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint._playSound (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.canBeShown (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.cancelFadeOut (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.enqueued (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.getPriority (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.hide (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.isOutdated (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.setMaxPriority (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_METHOD → gui.battle_control.controllers.battle_hints.queues.BattleHint.show (Runtime class dictionary)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.minDisplayTimeLeft (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.minShowTime (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.model (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.params (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.showTime (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.unique (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — DECLARES_PROPERTY → gui.battle_control.controllers.battle_hints.queues.BattleHint.uniqueName (Runtime property descriptor)
- gui.battle_control.controllers.battle_hints.queues.BattleHint — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.battle_hints.queues — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.queues — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.battle_control.controllers.battle_hints.queues — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.queues — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.queues — IMPORTS → time (Runtime module namespace reference)
- gui.battle_control.controllers.battle_hints.queues — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:06Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 52 relationships.
