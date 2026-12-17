# helpers.fixed_dict runtime API

- Module: helpers.fixed_dict
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:28Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### helpers.fixed_dict

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "RoleEquipmentState", 
    "StateWithTimeInterval", 
    "StatusWithTimeInterval", 
    "TimeInterval", 
    "VisualScriptEquipmentPublicState", 
    "VisualScriptEquipmentState", 
    "absolute_import", 
    "getRoleEquipmentState", 
    "getStateWithTimeInterval", 
    "getStatusWithTimeInterval", 
    "getTimeInterval", 
    "getVisualScriptEquipmentPublicState", 
    "getVisualScriptEquipmentState", 
    "namedtuple", 
    "typing"
  ]
}

### helpers.fixed_dict.RoleEquipmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RoleEquipmentState(level, progress)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "progress"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.RoleEquipmentState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.RoleEquipmentState", 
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

### helpers.fixed_dict.RoleEquipmentState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RoleEquipmentState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.RoleEquipmentState", 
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

### helpers.fixed_dict.RoleEquipmentState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RoleEquipmentState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.RoleEquipmentState", 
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

### helpers.fixed_dict.RoleEquipmentState.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.RoleEquipmentState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.RoleEquipmentState"
}

### helpers.fixed_dict.StateWithTimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TimeInterval(stateID, timeInterval, isSourceVehicle)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSourceVehicle", 
    "stateID", 
    "timeInterval"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.StateWithTimeInterval._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval", 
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

### helpers.fixed_dict.StateWithTimeInterval._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TimeInterval object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval", 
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

### helpers.fixed_dict.StateWithTimeInterval._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TimeInterval object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval", 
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

### helpers.fixed_dict.StateWithTimeInterval.isSourceVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StateWithTimeInterval.stateID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StateWithTimeInterval.timeInterval

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StateWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

StatusWithTimeInterval(statusID, startTime, endTime)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "startTime", 
    "statusID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.StatusWithTimeInterval._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval", 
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

### helpers.fixed_dict.StatusWithTimeInterval._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new StatusWithTimeInterval object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval", 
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

### helpers.fixed_dict.StatusWithTimeInterval._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new StatusWithTimeInterval object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval", 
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

### helpers.fixed_dict.StatusWithTimeInterval.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.StatusWithTimeInterval.statusID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.StatusWithTimeInterval"
}

### helpers.fixed_dict.TimeInterval

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TimeInterval(startTime, endTime)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "startTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.TimeInterval._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.TimeInterval", 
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

### helpers.fixed_dict.TimeInterval._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TimeInterval object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.TimeInterval", 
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

### helpers.fixed_dict.TimeInterval._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TimeInterval object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.TimeInterval", 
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

### helpers.fixed_dict.TimeInterval.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.TimeInterval.startTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.TimeInterval"
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VisualScriptEquipmentPublicState(stage,)

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "stage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.VisualScriptEquipmentPublicState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState", 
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

### helpers.fixed_dict.VisualScriptEquipmentPublicState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VisualScriptEquipmentPublicState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState", 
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

### helpers.fixed_dict.VisualScriptEquipmentPublicState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VisualScriptEquipmentPublicState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState", 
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

### helpers.fixed_dict.VisualScriptEquipmentPublicState.stage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentPublicState"
}

### helpers.fixed_dict.VisualScriptEquipmentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VisualScriptEquipmentState(quantity, endTime, totalTime, prevStage, stage, locked)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "endTime", 
    "locked", 
    "prevStage", 
    "quantity", 
    "stage", 
    "totalTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### helpers.fixed_dict.VisualScriptEquipmentState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState", 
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

### helpers.fixed_dict.VisualScriptEquipmentState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VisualScriptEquipmentState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState", 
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

### helpers.fixed_dict.VisualScriptEquipmentState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VisualScriptEquipmentState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState", 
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

### helpers.fixed_dict.VisualScriptEquipmentState.endTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.locked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.prevStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.quantity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.stage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.VisualScriptEquipmentState.totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.fixed_dict.VisualScriptEquipmentState"
}

### helpers.fixed_dict.getRoleEquipmentState

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.fixed_dict.getStateWithTimeInterval

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.fixed_dict.getStatusWithTimeInterval

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fixedDict", 
      "statusEnum"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.fixed_dict.getTimeInterval

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.fixed_dict.getVisualScriptEquipmentPublicState

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.fixed_dict.getVisualScriptEquipmentState

- Kind: function
- Signature: (fixedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fixedDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/fixed_dict.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.fixed_dict.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.fixed_dict.RoleEquipmentState — DECLARES_METHOD → helpers.fixed_dict.RoleEquipmentState._asdict (Runtime class dictionary)
- helpers.fixed_dict.RoleEquipmentState — DECLARES_METHOD → helpers.fixed_dict.RoleEquipmentState._make (Runtime class dictionary)
- helpers.fixed_dict.RoleEquipmentState — DECLARES_METHOD → helpers.fixed_dict.RoleEquipmentState._replace (Runtime class dictionary)
- helpers.fixed_dict.RoleEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.RoleEquipmentState.level (Runtime property descriptor)
- helpers.fixed_dict.RoleEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.RoleEquipmentState.progress (Runtime property descriptor)
- helpers.fixed_dict.RoleEquipmentState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.StateWithTimeInterval — DECLARES_METHOD → helpers.fixed_dict.StateWithTimeInterval._asdict (Runtime class dictionary)
- helpers.fixed_dict.StateWithTimeInterval — DECLARES_METHOD → helpers.fixed_dict.StateWithTimeInterval._make (Runtime class dictionary)
- helpers.fixed_dict.StateWithTimeInterval — DECLARES_METHOD → helpers.fixed_dict.StateWithTimeInterval._replace (Runtime class dictionary)
- helpers.fixed_dict.StateWithTimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.StateWithTimeInterval.isSourceVehicle (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.StateWithTimeInterval.stateID (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.StateWithTimeInterval.timeInterval (Runtime property descriptor)
- helpers.fixed_dict.StateWithTimeInterval — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.StatusWithTimeInterval — DECLARES_METHOD → helpers.fixed_dict.StatusWithTimeInterval._asdict (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval — DECLARES_METHOD → helpers.fixed_dict.StatusWithTimeInterval._make (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval — DECLARES_METHOD → helpers.fixed_dict.StatusWithTimeInterval._replace (Runtime class dictionary)
- helpers.fixed_dict.StatusWithTimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.StatusWithTimeInterval.endTime (Runtime property descriptor)
- helpers.fixed_dict.StatusWithTimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.StatusWithTimeInterval.startTime (Runtime property descriptor)
- helpers.fixed_dict.StatusWithTimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.StatusWithTimeInterval.statusID (Runtime property descriptor)
- helpers.fixed_dict.StatusWithTimeInterval — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.TimeInterval — DECLARES_METHOD → helpers.fixed_dict.TimeInterval._asdict (Runtime class dictionary)
- helpers.fixed_dict.TimeInterval — DECLARES_METHOD → helpers.fixed_dict.TimeInterval._make (Runtime class dictionary)
- helpers.fixed_dict.TimeInterval — DECLARES_METHOD → helpers.fixed_dict.TimeInterval._replace (Runtime class dictionary)
- helpers.fixed_dict.TimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.TimeInterval.endTime (Runtime property descriptor)
- helpers.fixed_dict.TimeInterval — DECLARES_PROPERTY → helpers.fixed_dict.TimeInterval.startTime (Runtime property descriptor)
- helpers.fixed_dict.TimeInterval — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.VisualScriptEquipmentPublicState — DECLARES_METHOD → helpers.fixed_dict.VisualScriptEquipmentPublicState._asdict (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentPublicState — DECLARES_METHOD → helpers.fixed_dict.VisualScriptEquipmentPublicState._make (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentPublicState — DECLARES_METHOD → helpers.fixed_dict.VisualScriptEquipmentPublicState._replace (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentPublicState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentPublicState.stage (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentPublicState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_METHOD → helpers.fixed_dict.VisualScriptEquipmentState._asdict (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_METHOD → helpers.fixed_dict.VisualScriptEquipmentState._make (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_METHOD → helpers.fixed_dict.VisualScriptEquipmentState._replace (Runtime class dictionary)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentState.endTime (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentState.locked (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentState.prevStage (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentState.quantity (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentState.stage (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState — DECLARES_PROPERTY → helpers.fixed_dict.VisualScriptEquipmentState.totalTime (Runtime property descriptor)
- helpers.fixed_dict.VisualScriptEquipmentState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- helpers.fixed_dict — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:28Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 42 relationships.
