# streamIDs runtime API

- Module: streamIDs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:31Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### streamIDs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CHAT_INITIALIZATION_ID", 
    "RangeStreamIDCallbacks", 
    "STREAM_ID_ACCOUNT_CMDS_MAX", 
    "STREAM_ID_ACCOUNT_CMDS_MIN", 
    "STREAM_ID_AVATAR_BATTLE_RESULTS", 
    "STREAM_ID_AVATAR_EMPTY_BATTLE_RESULTS", 
    "STREAM_ID_CHAT_MAX", 
    "STREAM_ID_CHAT_MIN", 
    "absolute_import", 
    "print_function", 
    "xrange"
  ]
}

### streamIDs.CHAT_INITIALIZATION_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.RangeStreamIDCallbacks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_RangeStreamIDCallbacks__getKeySequence", 
    "addRangeCallback", 
    "clear", 
    "delRangeCallback", 
    "getCallbackForStreamID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### streamIDs.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "streamIDs.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "range"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### streamIDs.RangeStreamIDCallbacks.addRangeCallback

- Kind: method
- Signature: (self, range, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "streamIDs.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "range", 
      "callback"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### streamIDs.RangeStreamIDCallbacks.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "streamIDs.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### streamIDs.RangeStreamIDCallbacks.delRangeCallback

- Kind: method
- Signature: (self, range)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "streamIDs.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "range"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### streamIDs.RangeStreamIDCallbacks.getCallbackForStreamID

- Kind: method
- Signature: (self, streamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "streamIDs.RangeStreamIDCallbacks", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "streamID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/streamIDs.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### streamIDs.STREAM_ID_ACCOUNT_CMDS_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_ACCOUNT_CMDS_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_AVATAR_BATTLE_RESULTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_AVATAR_EMPTY_BATTLE_RESULTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_CHAT_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.STREAM_ID_CHAT_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### streamIDs.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- streamIDs.RangeStreamIDCallbacks — DECLARES_METHOD → streamIDs.RangeStreamIDCallbacks._RangeStreamIDCallbacks__getKeySequence (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks — DECLARES_METHOD → streamIDs.RangeStreamIDCallbacks.addRangeCallback (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks — DECLARES_METHOD → streamIDs.RangeStreamIDCallbacks.clear (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks — DECLARES_METHOD → streamIDs.RangeStreamIDCallbacks.delRangeCallback (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks — DECLARES_METHOD → streamIDs.RangeStreamIDCallbacks.getCallbackForStreamID (Runtime class dictionary)
- streamIDs.RangeStreamIDCallbacks — INHERITS → __builtin__.object (Runtime class __bases__)
- streamIDs.xrange — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:31Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 7 relationships.
