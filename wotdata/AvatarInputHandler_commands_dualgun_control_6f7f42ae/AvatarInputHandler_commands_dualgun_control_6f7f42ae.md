# AvatarInputHandler.commands.dualgun_control runtime API

- Module: AvatarInputHandler.commands.dualgun_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:54Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### AvatarInputHandler.commands.dualgun_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "CommandMapping", 
    "DUALGUN_CHARGER_ACTION_TYPE", 
    "DUALGUN_CHARGER_STATUS", 
    "DUAL_GUN", 
    "DualGunController", 
    "InputHandlerCommand", 
    "ShotController", 
    "ShotStates", 
    "_logger", 
    "absolute_import", 
    "gui_event_dispatcher", 
    "logging"
  ]
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.DUALGUN_CHARGER_ACTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CANCEL", 
    "START_IMMEDIATELY", 
    "START_WITH_DELAY"
  ], 
  "bases": []
}

### AvatarInputHandler.commands.dualgun_control.DUALGUN_CHARGER_STATUS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "APPLIED", 
    "BEFORE_PREPARING", 
    "CANCELED", 
    "PREPARING", 
    "UNAVAILABLE"
  ], 
  "bases": []
}

### AvatarInputHandler.commands.dualgun_control.DUAL_GUN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ACTIVE_GUN", 
    "COOLDOWNS", 
    "GUN_STATE", 
    "RELOAD_ORDER"
  ], 
  "bases": []
}

### AvatarInputHandler.commands.dualgun_control.DualGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "cancelShootKeyEvent", 
    "handleKeyEvent", 
    "isShotLocked", 
    "updateChargeState"
  ], 
  "bases": [
    "AvatarInputHandler.commands.input_handler_command.InputHandlerCommand"
  ]
}

### AvatarInputHandler.commands.dualgun_control.DualGunController.cancelShootKeyEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.DualGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.DualGunController.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.DualGunController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.DualGunController.isShotLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.dualgun_control.DualGunController"
}

### AvatarInputHandler.commands.dualgun_control.DualGunController.updateChargeState

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.DualGunController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.InputHandlerCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### AvatarInputHandler.commands.dualgun_control.InputHandlerCommand.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.InputHandlerCommand", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/input_handler_command.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.ShotController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ShotController__CHARGE_CANCEL_TIME_DEFAULT", 
    "_ShotController__PRE_CHARGE_INDICATION_DEFAULT", 
    "_ShotController__SINGLE_SHOT_THRESHOLD_DEFAULT", 
    "_ShotController__applyShoot", 
    "_ShotController__disable", 
    "_ShotController__setShootAvailable", 
    "isLocked", 
    "shootKeyEvent", 
    "updateState"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.commands.dualgun_control.ShotController._ShotController__applyShoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.ShotController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.ShotController._ShotController__disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.ShotController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direct"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.ShotController._ShotController__setShootAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.ShotController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.ShotController.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.commands.dualgun_control.ShotController"
}

### AvatarInputHandler.commands.dualgun_control.ShotController.shootKeyEvent

- Kind: method
- Signature: (self, actionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.ShotController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.ShotController.updateState

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.commands.dualgun_control.ShotController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/commands/dualgun_control.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.commands.dualgun_control.ShotStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DISABLED", 
    "PREPARING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.commands.dualgun_control._logger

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

- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.commands.dualgun_control.DualGunController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.DualGunController.cancelShootKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.DualGunController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.DualGunController.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.DualGunController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.DualGunController.updateChargeState (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.DualGunController — DECLARES_PROPERTY → AvatarInputHandler.commands.dualgun_control.DualGunController.isShotLocked (Runtime property descriptor)
- AvatarInputHandler.commands.dualgun_control.DualGunController — INHERITS → AvatarInputHandler.commands.input_handler_command.InputHandlerCommand (Runtime class __bases__)
- AvatarInputHandler.commands.dualgun_control.InputHandlerCommand — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.InputHandlerCommand.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.InputHandlerCommand — INHERITS → components_base.component.Component (Runtime class __bases__)
- AvatarInputHandler.commands.dualgun_control.ShotController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.ShotController._ShotController__applyShoot (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.ShotController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.ShotController._ShotController__disable (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.ShotController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.ShotController._ShotController__setShootAvailable (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.ShotController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.ShotController.shootKeyEvent (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.ShotController — DECLARES_METHOD → AvatarInputHandler.commands.dualgun_control.ShotController.updateState (Runtime class dictionary)
- AvatarInputHandler.commands.dualgun_control.ShotController — DECLARES_PROPERTY → AvatarInputHandler.commands.dualgun_control.ShotController.isLocked (Runtime property descriptor)
- AvatarInputHandler.commands.dualgun_control.ShotController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.commands.dualgun_control.ShotStates — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.commands.dualgun_control — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.commands.dualgun_control — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.commands.dualgun_control — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.commands.dualgun_control — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.commands.dualgun_control — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:54Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 27 relationships.
