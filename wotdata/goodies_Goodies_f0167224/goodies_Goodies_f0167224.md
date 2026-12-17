# goodies.Goodies runtime API

- Module: goodies.Goodies
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:50Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### goodies.Goodies

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ACTION_REASON_ID", 
    "GOODIE_STATE", 
    "GoodieException", 
    "GoodieResource", 
    "GoodieTarget", 
    "Goodies", 
    "LOG_DEBUG_DEV", 
    "LOG_WARNING", 
    "MAX_ACTIVE_BOOSTERS", 
    "SoftException", 
    "TYPE_CHECKING", 
    "WeakMethod", 
    "_ActualGoodiesDict", 
    "absolute_import", 
    "collections", 
    "decrementExpirationsInOrder", 
    "mergeExpirationsInto", 
    "viewitems", 
    "viewvalues"
  ]
}

### goodies.Goodies.ACTION_REASON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVATION", 
    "APPLYING", 
    "DEACTIVATION", 
    "END_OF_EFFECT", 
    "EXPIRATION_HAS_PASSED", 
    "EXTERNAL", 
    "GOODIE_DISABLED", 
    "GOODIE_ENABLED", 
    "UNKNOWN", 
    "USE_BY_HAS_PASSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### goodies.Goodies.GOODIE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "USED"
  ], 
  "bases": []
}

### goodies.Goodies.GoodieException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### goodies.Goodies.GoodieResource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_value", 
    "iterate", 
    "provideCompatibleValueDescr", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.Goodies.GoodieResource.iterate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.GoodieResource", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieResources.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.GoodieResource.provideCompatibleValueDescr

- Kind: method
- Signature: (cls, actualVal, isPercent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.GoodieResource", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "actualVal", 
      "isPercent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/GoodieResources.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.GoodieResource.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.Goodies.GoodieResource"
}

### goodies.Goodies.GoodieTarget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "limit", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.Goodies.GoodieTarget.limit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.Goodies.GoodieTarget"
}

### goodies.Goodies.GoodieTarget.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "goodies.Goodies.GoodieTarget"
}

### goodies.Goodies.Goodies

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_Goodies__append", 
    "_Goodies__checkDuplicateResources", 
    "_Goodies__decrement", 
    "_Goodies__erase", 
    "_Goodies__expire", 
    "_Goodies__getBestAvailableGoodie", 
    "_Goodies__removeCallback", 
    "_Goodies__show", 
    "_Goodies__updateActual", 
    "_Goodies__updateCallback", 
    "activate", 
    "activeGoodiesCount", 
    "activeIds", 
    "actual", 
    "actualIds", 
    "apply", 
    "deactivateAll", 
    "erase", 
    "evaluate", 
    "expire", 
    "extend", 
    "getFirstGoodie", 
    "isGoodieEnabled", 
    "load", 
    "remove", 
    "test"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### goodies.Goodies.Goodies._Goodies__append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "goodieDefinition", 
      "reasonID", 
      "state", 
      "finishTime", 
      "counter", 
      "expirations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__checkDuplicateResources

- Kind: method
- Signature: (self, allResourcesByType, affectedResource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "allResourcesByType", 
      "affectedResource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__decrement

- Kind: method
- Signature: (self, goodieID, amount, reasonID, skipActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "goodieID", 
      "amount", 
      "reasonID", 
      "skipActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__erase

- Kind: method
- Signature: (self, goodieID, reasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "reasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__expire

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__getBestAvailableGoodie

- Kind: method
- Signature: (self, target, resource, applyToZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "target", 
      "resource", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__removeCallback

- Kind: method
- Signature: (self, goodieID, reasonID, amountDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodieID", 
      "reasonID", 
      "amountDelta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__show

- Kind: method
- Signature: (self, target, resources, returnDeltas, applyToZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "target", 
      "resources", 
      "returnDeltas", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__updateActual

- Kind: method
- Signature: (self, goodieDefinition, newState, newFinishTime, newCounter, newExpirations, reasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "goodieDefinition", 
      "newState", 
      "newFinishTime", 
      "newCounter", 
      "newExpirations", 
      "reasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies._Goodies__updateCallback

- Kind: method
- Signature: (self, goodie, reasonID, amountDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goodie", 
      "reasonID", 
      "amountDelta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.activate

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.activeGoodiesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.activeIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.actual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.actualIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.apply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "target", 
      "resources", 
      "returnDeltas", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.deactivateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.erase

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.evaluate

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.expire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.extend

- Kind: method
- Signature: (self, goodieID, state, counter, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "goodieID", 
      "state", 
      "counter", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.getFirstGoodie

- Kind: method
- Signature: (self, target, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.isGoodieEnabled

- Kind: method
- Signature: (self, target, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.load

- Kind: method
- Signature: (self, goodieID, state, finishTime, counter, expirations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "goodieID", 
      "state", 
      "finishTime", 
      "counter", 
      "expirations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.remove

- Kind: method
- Signature: (self, goodieID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.Goodies.test

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies.Goodies", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "target", 
      "resources", 
      "returnDeltas", 
      "applyToZero"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### goodies.Goodies.LOG_WARNING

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

### goodies.Goodies.MAX_ACTIVE_BOOSTERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### goodies.Goodies.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### goodies.Goodies.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### goodies.Goodies.WeakMethod

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_alive", 
    "_func_ref", 
    "_meth_type"
  ], 
  "bases": [
    "__builtin__.weakref"
  ]
}

### goodies.Goodies._ActualGoodiesDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ActualGoodiesDict__getResource", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "checkResource", 
    "compareByResource"
  ], 
  "bases": [
    "_abcoll.MutableMapping", 
    "__builtin__.dict"
  ]
}

### goodies.Goodies._ActualGoodiesDict._ActualGoodiesDict__getResource

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies._ActualGoodiesDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies._ActualGoodiesDict.checkResource

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies._ActualGoodiesDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies._ActualGoodiesDict.compareByResource

- Kind: method
- Signature: (self, goodieID, anotherGoodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "goodies.Goodies._ActualGoodiesDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goodieID", 
      "anotherGoodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.decrementExpirationsInOrder

- Kind: function
- Signature: (amountToRemove, oldExpirations)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "amountToRemove", 
      "oldExpirations"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.mergeExpirationsInto

- Kind: function
- Signature: (source, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "source", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/goodies/Goodie.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### goodies.Goodies.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### goodies.Goodies.viewvalues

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

- goodies.Goodies.ACTION_REASON_ID — INHERITS → enum.IntEnum (Runtime class __bases__)
- goodies.Goodies.GoodieException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- goodies.Goodies.GoodieResource — DECLARES_METHOD → goodies.Goodies.GoodieResource.iterate (Runtime class dictionary)
- goodies.Goodies.GoodieResource — DECLARES_METHOD → goodies.Goodies.GoodieResource.provideCompatibleValueDescr (Runtime class dictionary)
- goodies.Goodies.GoodieResource — DECLARES_PROPERTY → goodies.Goodies.GoodieResource.value (Runtime property descriptor)
- goodies.Goodies.GoodieResource — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.Goodies.GoodieTarget — DECLARES_PROPERTY → goodies.Goodies.GoodieTarget.limit (Runtime property descriptor)
- goodies.Goodies.GoodieTarget — DECLARES_PROPERTY → goodies.Goodies.GoodieTarget.targetID (Runtime property descriptor)
- goodies.Goodies.GoodieTarget — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__append (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__checkDuplicateResources (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__decrement (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__erase (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__expire (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__getBestAvailableGoodie (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__removeCallback (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__show (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__updateActual (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies._Goodies__updateCallback (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.activate (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.activeGoodiesCount (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.activeIds (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.actual (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.actualIds (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.apply (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.deactivateAll (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.erase (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.evaluate (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.expire (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.extend (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.getFirstGoodie (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.isGoodieEnabled (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.load (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.remove (Runtime class dictionary)
- goodies.Goodies.Goodies — DECLARES_METHOD → goodies.Goodies.Goodies.test (Runtime class dictionary)
- goodies.Goodies.Goodies — INHERITS → __builtin__.object (Runtime class __bases__)
- goodies.Goodies.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- goodies.Goodies.WeakMethod — INHERITS → __builtin__.weakref (Runtime class __bases__)
- goodies.Goodies._ActualGoodiesDict — DECLARES_METHOD → goodies.Goodies._ActualGoodiesDict._ActualGoodiesDict__getResource (Runtime class dictionary)
- goodies.Goodies._ActualGoodiesDict — DECLARES_METHOD → goodies.Goodies._ActualGoodiesDict.checkResource (Runtime class dictionary)
- goodies.Goodies._ActualGoodiesDict — DECLARES_METHOD → goodies.Goodies._ActualGoodiesDict.compareByResource (Runtime class dictionary)
- goodies.Goodies._ActualGoodiesDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- goodies.Goodies._ActualGoodiesDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- goodies.Goodies — IMPORTS → collections (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:50Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 44 relationships.
