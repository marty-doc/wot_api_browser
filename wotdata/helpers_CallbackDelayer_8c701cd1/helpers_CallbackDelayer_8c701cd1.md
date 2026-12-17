# helpers.CallbackDelayer runtime API

- Module: helpers.CallbackDelayer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:16Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### helpers.CallbackDelayer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "Callable", 
    "CallbackDelayer", 
    "CallbackPauseManager", 
    "CallbacksSetByID", 
    "DelayedRequest", 
    "Dict", 
    "ICallbackDelayer", 
    "TimeDeltaMeter", 
    "absolute_import", 
    "functools", 
    "namedtuple", 
    "viewvalues"
  ]
}

### helpers.CallbackDelayer.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### helpers.CallbackDelayer.CallbackDelayer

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

### helpers.CallbackDelayer.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer", 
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

### helpers.CallbackDelayer.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer", 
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

### helpers.CallbackDelayer.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer", 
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

### helpers.CallbackDelayer.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer", 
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

### helpers.CallbackDelayer.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer", 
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

### helpers.CallbackDelayer.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackDelayer", 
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

### helpers.CallbackDelayer.CallbackPauseManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackPauseManager__addDelayedCallback", 
    "_CallbackPauseManager__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "pauseCallbacks", 
    "resumeCallbacks", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__addDelayedCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.delayCallback

- Kind: method
- Signature: (self, delay, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delay", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.pauseCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.resumeCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbackPauseManager.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbackPauseManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbacksSetByID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbacksSetByID__callbackIDs", 
    "_CallbacksSetByID__funcWrapper", 
    "clear", 
    "delayCallback", 
    "hasDelayedCallbackID", 
    "stopCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.CallbackDelayer.CallbacksSetByID._CallbacksSetByID__funcWrapper

- Kind: method
- Signature: (self, uniqueID, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.CallbacksSetByID.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbacksSetByID.delayCallback

- Kind: method
- Signature: (self, uniqueID, seconds, function, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "uniqueID", 
      "seconds", 
      "function"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.CallbacksSetByID.hasDelayedCallbackID

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.CallbacksSetByID.stopCallback

- Kind: method
- Signature: (self, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.CallbacksSetByID", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.DelayedRequest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DelayedRequest(ID, queuedTime, delay, func, args, kwargs)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ID", 
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "delay", 
    "func", 
    "kwargs", 
    "queuedTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.CallbackDelayer.DelayedRequest.ID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

### helpers.CallbackDelayer.DelayedRequest._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.DelayedRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.DelayedRequest._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DelayedRequest object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.DelayedRequest", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.DelayedRequest._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DelayedRequest object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.DelayedRequest", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.DelayedRequest.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

### helpers.CallbackDelayer.DelayedRequest.delay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

### helpers.CallbackDelayer.DelayedRequest.func

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

### helpers.CallbackDelayer.DelayedRequest.kwargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

### helpers.CallbackDelayer.DelayedRequest.queuedTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.CallbackDelayer.DelayedRequest"
}

### helpers.CallbackDelayer.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### helpers.CallbackDelayer.ICallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clearCallbacks", 
    "delayCallback", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.CallbackDelayer.ICallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.ICallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer", 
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
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.ICallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.ICallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.ICallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.CallbackDelayer.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.CallbackDelayer.TimeDeltaMeter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.CallbackDelayer.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.CallbackDelayer.viewvalues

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

- helpers.CallbackDelayer.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- helpers.CallbackDelayer.CallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.CallbackDelayer.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.CallbackDelayer.destroy (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.CallbackDelayer.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__addDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager._CallbackPauseManager__funcWrapper (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.clearCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.destroy (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.hasDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.pauseCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.resumeCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — DECLARES_METHOD → helpers.CallbackDelayer.CallbackPauseManager.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbackPauseManager — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- helpers.CallbackDelayer.CallbacksSetByID — DECLARES_METHOD → helpers.CallbackDelayer.CallbacksSetByID._CallbacksSetByID__funcWrapper (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID — DECLARES_METHOD → helpers.CallbackDelayer.CallbacksSetByID.clear (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID — DECLARES_METHOD → helpers.CallbackDelayer.CallbacksSetByID.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID — DECLARES_METHOD → helpers.CallbackDelayer.CallbacksSetByID.hasDelayedCallbackID (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID — DECLARES_METHOD → helpers.CallbackDelayer.CallbacksSetByID.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.CallbacksSetByID — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_METHOD → helpers.CallbackDelayer.DelayedRequest._asdict (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_METHOD → helpers.CallbackDelayer.DelayedRequest._make (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_METHOD → helpers.CallbackDelayer.DelayedRequest._replace (Runtime class dictionary)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_PROPERTY → helpers.CallbackDelayer.DelayedRequest.ID (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_PROPERTY → helpers.CallbackDelayer.DelayedRequest.args (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_PROPERTY → helpers.CallbackDelayer.DelayedRequest.delay (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_PROPERTY → helpers.CallbackDelayer.DelayedRequest.func (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_PROPERTY → helpers.CallbackDelayer.DelayedRequest.kwargs (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest — DECLARES_PROPERTY → helpers.CallbackDelayer.DelayedRequest.queuedTime (Runtime property descriptor)
- helpers.CallbackDelayer.DelayedRequest — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.CallbackDelayer.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- helpers.CallbackDelayer.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- helpers.CallbackDelayer.ICallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.ICallbackDelayer.clearCallbacks (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.ICallbackDelayer.delayCallback (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.ICallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer — DECLARES_METHOD → helpers.CallbackDelayer.ICallbackDelayer.stopCallback (Runtime class dictionary)
- helpers.CallbackDelayer.ICallbackDelayer — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer.TimeDeltaMeter — DECLARES_METHOD → helpers.CallbackDelayer.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- helpers.CallbackDelayer.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.CallbackDelayer — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.CallbackDelayer — IMPORTS → functools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:16Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 46 relationships.
