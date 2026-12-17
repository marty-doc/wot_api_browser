# gui.shared.utils.requesters.GoodiesRequester runtime API

- Module: gui.shared.utils.requesters.GoodiesRequester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:32Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.GoodiesRequester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "GoodieVariable", 
    "GoodiesRequester", 
    "IGoodiesRequester", 
    "_ClanReserveInfo", 
    "absolute_import", 
    "iteritems", 
    "namedtuple"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

GoodieVariable(state, finishTime, count, expirations)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expirations", 
    "finishTime", 
    "state"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable", 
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

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new GoodieVariable object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable", 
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

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new GoodieVariable object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable", 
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

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.expirations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.finishTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodieVariable"
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IGoodiesRequester"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.getActiveClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/GoodiesRequester.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getActiveClanReserves", 
    "goodies"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.getActiveClanReserves

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 1255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester"
}

### gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo"
  ]
}

### gui.shared.utils.requesters.GoodiesRequester.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.utils.requesters.GoodiesRequester.namedtuple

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

- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._make (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable._replace (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.count (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.expirations (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.finishTime (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodieVariable.state (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodieVariable — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.GoodiesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IGoodiesRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester — DECLARES_METHOD → gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.getActiveClanReserves (Runtime class dictionary)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester.goodies (Runtime property descriptor)
- gui.shared.utils.requesters.GoodiesRequester.IGoodiesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo — INHERITS → gui.shared.utils.requesters.GoodiesRequester._ClanReserveInfo (Runtime class __bases__)
- gui.shared.utils.requesters.GoodiesRequester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:32Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
