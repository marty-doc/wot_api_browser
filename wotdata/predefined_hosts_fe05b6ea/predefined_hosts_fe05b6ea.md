# predefined_hosts runtime API

- Module: predefined_hosts
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:28Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### predefined_hosts

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "AUTO_LOGIN_QUERY_ENABLED", 
    "AUTO_LOGIN_QUERY_STATE", 
    "AUTO_LOGIN_QUERY_TIMEOUT", 
    "AUTO_LOGIN_QUERY_URL", 
    "BigWorld", 
    "BitmaskHelper", 
    "CSIS_ACTION", 
    "CSIS_REQUEST_TIMEOUT", 
    "CSIS_REQUEST_TIMER", 
    "Event", 
    "EventManager", 
    "HOST_AVAILABILITY", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "ONE_MINUTE", 
    "PING_STATUSES", 
    "PingData", 
    "REQUEST_RATE", 
    "ResMgr", 
    "UNDEFINED_PING_VAL", 
    "_CSISRequestWorker", 
    "_CSISResponseParser", 
    "_DEFAULT_PING_DATA", 
    "_DEFINED_PING_VAL", 
    "_HostItem", 
    "_LOW_PING_BOUNDARY_VAL", 
    "_LoginAppUrlIterator", 
    "_NORM_PING_BOUNDARY_VAL", 
    "_PING_COOLDOWN_TIME", 
    "_PING_FORCE_COOLDOWN_TIME", 
    "_PingRequester", 
    "_PreDefinedHostList", 
    "_createDefaultCSISResponse", 
    "_csisQueryMutex", 
    "_getCSISWorker", 
    "_getPingStatus", 
    "_isReplay", 
    "absolute_import", 
    "constants", 
    "g_preDefinedHosts", 
    "getHostURL", 
    "i18n", 
    "namedtuple", 
    "operator", 
    "parse", 
    "random", 
    "request", 
    "threading", 
    "time", 
    "viewitems"
  ]
}

### predefined_hosts.AUTO_LOGIN_QUERY_ENABLED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### predefined_hosts.AUTO_LOGIN_QUERY_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMPLETED", 
    "CSIS_RESPONSE_RECEIVED", 
    "DEFAULT", 
    "PING_PERFORMED", 
    "START"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.AUTO_LOGIN_QUERY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts.AUTO_LOGIN_QUERY_URL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### predefined_hosts.BitmaskHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.BitmaskHelper.add

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.addIfNot

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.getSetBitIndexes

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.getSetBitsCount

- Kind: method
- Signature: (cls, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.hasAllBitsSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.hasAnyBitSet

- Kind: method
- Signature: (cls, number, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "mask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.isBitSet

- Kind: method
- Signature: (cls, number, bitIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "number", 
      "bitIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.iterateInt64SetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.iterateSetBitsIndexes

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.remove

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.BitmaskHelper.removeIfHas

- Kind: method
- Signature: (cls, mask, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.BitmaskHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "mask", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.CSIS_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AUTO_LOGIN_REQUEST", 
    "DEFAULT", 
    "UPDATE_ON_TIME"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### predefined_hosts.CSIS_REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts.CSIS_REQUEST_TIMER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### predefined_hosts.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts.EventManager"
}

### predefined_hosts.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.HOST_AVAILABILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.LOG_DEBUG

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

### predefined_hosts.LOG_NOTE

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
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### predefined_hosts.LOG_WARNING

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

### predefined_hosts.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts.PING_STATUSES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.PingData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PingData(value, status)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "status", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### predefined_hosts.PingData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts.PingData", 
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

### predefined_hosts.PingData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PingData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "predefined_hosts.PingData", 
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

### predefined_hosts.PingData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PingData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "predefined_hosts.PingData", 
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

### predefined_hosts.PingData.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.PingData.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts.PingData"
}

### predefined_hosts.REQUEST_RATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALWAYS", 
    "NEVER", 
    "ON_REQUEST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts.UNDEFINED_PING_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts._CSISRequestWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeUrl", 
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### predefined_hosts._CSISRequestWorker._makeUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._CSISRequestWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._CSISRequestWorker.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._CSISRequestWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._CSISResponseParser

- Kind: function
- Signature: (out, requestedIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "out", 
      "requestedIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._DEFAULT_PING_DATA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "value", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "status", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "predefined_hosts.PingData"
}

### predefined_hosts._DEFINED_PING_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts._HostItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HostItem(name, shortName, url, urlToken, urlIterator, keyPath, areaID, peripheryID)

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaID", 
    "keyPath", 
    "name", 
    "peripheryID", 
    "shortName", 
    "url", 
    "urlIterator", 
    "urlToken"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### predefined_hosts._HostItem._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._HostItem", 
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

### predefined_hosts._HostItem._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HostItem object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "predefined_hosts._HostItem", 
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

### predefined_hosts._HostItem._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HostItem object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "predefined_hosts._HostItem", 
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

### predefined_hosts._HostItem.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.keyPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.shortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.urlIterator

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._HostItem.urlToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._HostItem"
}

### predefined_hosts._LOW_PING_BOUNDARY_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts._LoginAppUrlIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "end", 
    "nextUrl", 
    "resume", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### predefined_hosts._LoginAppUrlIterator.end

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._LoginAppUrlIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._LoginAppUrlIterator.nextUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._LoginAppUrlIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._LoginAppUrlIterator.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._LoginAppUrlIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._LoginAppUrlIterator.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._LoginAppUrlIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._NORM_PING_BOUNDARY_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts._PING_COOLDOWN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts._PING_FORCE_COOLDOWN_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### predefined_hosts._PingRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PingRequester__pingCallback", 
    "_PingRequester__updatePing", 
    "clear", 
    "fini", 
    "request", 
    "result"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts._PingRequester._PingRequester__pingCallback

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PingRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PingRequester._PingRequester__updatePing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PingRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pingData", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PingRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PingRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PingRequester.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PingRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PingRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PingRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheries", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PingRequester.result

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PingRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_PreDefinedHostList__autoLoginQueryCompleted", 
    "_PreDefinedHostList__choiceFromRecommended", 
    "_PreDefinedHostList__cleanCsisTimerCallback", 
    "_PreDefinedHostList__filterRecommendedByPing", 
    "_PreDefinedHostList__finishCsisQuery", 
    "_PreDefinedHostList__onCsisTimer", 
    "_PreDefinedHostList__onPingPerformed", 
    "_PreDefinedHostList__receiveAutoLoginCSISResponse", 
    "_PreDefinedHostList__receiveCsisResponse", 
    "_PreDefinedHostList__sendCsisQuery", 
    "_PreDefinedHostList__startCsisTimer", 
    "_determineRecommendHost", 
    "_makeHostItem", 
    "autoLoginQuery", 
    "byName", 
    "byUrl", 
    "fini", 
    "first", 
    "getDefaultCSISStatus", 
    "getHostPingData", 
    "getPingResult", 
    "getSimpleHostsList", 
    "hosts", 
    "hostsWithRoaming", 
    "isRoamingPeriphery", 
    "lastRoamingHosts", 
    "peripheries", 
    "periphery", 
    "predefined", 
    "readScriptConfig", 
    "requestPing", 
    "resetQueryResult", 
    "roaming", 
    "roamingHosts", 
    "setAvailablePeripheriesByRoutingGroup", 
    "shortList", 
    "startCSISUpdate", 
    "stopCSISUpdate", 
    "urlIterator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__autoLoginQueryCompleted

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__choiceFromRecommended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__cleanCsisTimerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__filterRecommendedByPing

- Kind: method
- Signature: (self, recommended)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recommended"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__finishCsisQuery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__onCsisTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__onPingPerformed

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveAutoLoginCSISResponse

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveCsisResponse

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__sendCsisQuery

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._PreDefinedHostList__startCsisTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._determineRecommendHost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList._makeHostItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "name", 
      "shortName", 
      "url", 
      "urlToken", 
      "urlIterator", 
      "keyPath", 
      "areaID", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.autoLoginQuery

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.byName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.byUrl

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.first

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.getDefaultCSISStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.getHostPingData

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "host"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.getPingResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.getSimpleHostsList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "hosts", 
      "withShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.hosts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.hostsWithRoaming

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.isRoamingPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.lastRoamingHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts._PreDefinedHostList.peripheries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.periphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "useRoaming"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.predefined

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.readScriptConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "userDataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.requestPing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.resetQueryResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.roaming

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.roamingHosts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.setAvailablePeripheriesByRoutingGroup

- Kind: method
- Signature: (self, availablePeripheries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "availablePeripheries"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.shortList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.startCSISUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.stopCSISUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._PreDefinedHostList.urlIterator

- Kind: method
- Signature: (self, primary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "predefined_hosts._PreDefinedHostList", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "primary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._createDefaultCSISResponse

- Kind: function
- Signature: (requestedIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestedIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._getCSISWorker

- Kind: function
- Signature: (csisUrl, receiveCsisResponse, peripheries)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "csisUrl", 
      "receiveCsisResponse", 
      "peripheries"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._getPingStatus

- Kind: function
- Signature: (pingVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pingVal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts._isReplay

- Kind: function
- Signature: (opType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "opType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.g_preDefinedHosts

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    {
      "name": "onCsisQueryComplete", 
      "type": "Event.Event"
    }, 
    {
      "name": "_hosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__pingRequester", 
      "type": "predefined_hosts._PingRequester"
    }, 
    {
      "name": "_isDataLoaded", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PreDefinedHostList__csisAction", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_urlMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__autoLoginQueryState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onCsisQueryStart", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__recommended", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__csisResponse", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__csisUrl", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_PreDefinedHostList__csisCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_nameMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_PreDefinedHostList__lastRoamingHosts", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_peripheryMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "onPingPerformed", 
      "type": "Event.Event"
    }, 
    {
      "name": "_PreDefinedHostList__availablePeripheriesByRoutingGroup", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PreDefinedHostList__queryCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_PreDefinedHostList__lastCsisUpdateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_isCSISQueryInProgress", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "predefined_hosts._PreDefinedHostList"
}

### predefined_hosts.getHostURL

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "token2", 
      "useIterator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/predefined_hosts.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### predefined_hosts.namedtuple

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

### predefined_hosts.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- predefined_hosts.AUTO_LOGIN_QUERY_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.add (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.addIfNot (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.isBitSet (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.remove (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — DECLARES_METHOD → predefined_hosts.BitmaskHelper.removeIfHas (Runtime class dictionary)
- predefined_hosts.BitmaskHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts.CSIS_ACTION — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- predefined_hosts.EventManager — DECLARES_METHOD → predefined_hosts.EventManager.clear (Runtime class dictionary)
- predefined_hosts.EventManager — DECLARES_METHOD → predefined_hosts.EventManager.register (Runtime class dictionary)
- predefined_hosts.EventManager — DECLARES_PROPERTY → predefined_hosts.EventManager.hasAnyListener (Runtime property descriptor)
- predefined_hosts.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts.Event — DECLARES_METHOD → predefined_hosts.Event.clear (Runtime class dictionary)
- predefined_hosts.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- predefined_hosts.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts.PING_STATUSES — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts.PingData — DECLARES_METHOD → predefined_hosts.PingData._asdict (Runtime class dictionary)
- predefined_hosts.PingData — DECLARES_METHOD → predefined_hosts.PingData._make (Runtime class dictionary)
- predefined_hosts.PingData — DECLARES_METHOD → predefined_hosts.PingData._replace (Runtime class dictionary)
- predefined_hosts.PingData — DECLARES_PROPERTY → predefined_hosts.PingData.status (Runtime property descriptor)
- predefined_hosts.PingData — DECLARES_PROPERTY → predefined_hosts.PingData.value (Runtime property descriptor)
- predefined_hosts.PingData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- predefined_hosts.REQUEST_RATE — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts._CSISRequestWorker — DECLARES_METHOD → predefined_hosts._CSISRequestWorker._makeUrl (Runtime class dictionary)
- predefined_hosts._CSISRequestWorker — DECLARES_METHOD → predefined_hosts._CSISRequestWorker.run (Runtime class dictionary)
- predefined_hosts._CSISRequestWorker — INHERITS → threading.Thread (Runtime class __bases__)
- predefined_hosts._HostItem — DECLARES_METHOD → predefined_hosts._HostItem._asdict (Runtime class dictionary)
- predefined_hosts._HostItem — DECLARES_METHOD → predefined_hosts._HostItem._make (Runtime class dictionary)
- predefined_hosts._HostItem — DECLARES_METHOD → predefined_hosts._HostItem._replace (Runtime class dictionary)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.areaID (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.keyPath (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.name (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.peripheryID (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.shortName (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.url (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.urlIterator (Runtime property descriptor)
- predefined_hosts._HostItem — DECLARES_PROPERTY → predefined_hosts._HostItem.urlToken (Runtime property descriptor)
- predefined_hosts._HostItem — INHERITS → __builtin__.tuple (Runtime class __bases__)
- predefined_hosts._LoginAppUrlIterator — DECLARES_METHOD → predefined_hosts._LoginAppUrlIterator.end (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator — DECLARES_METHOD → predefined_hosts._LoginAppUrlIterator.nextUrl (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator — DECLARES_METHOD → predefined_hosts._LoginAppUrlIterator.resume (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator — DECLARES_METHOD → predefined_hosts._LoginAppUrlIterator.suspend (Runtime class dictionary)
- predefined_hosts._LoginAppUrlIterator — INHERITS → __builtin__.list (Runtime class __bases__)
- predefined_hosts._PingRequester — DECLARES_METHOD → predefined_hosts._PingRequester._PingRequester__pingCallback (Runtime class dictionary)
- predefined_hosts._PingRequester — DECLARES_METHOD → predefined_hosts._PingRequester._PingRequester__updatePing (Runtime class dictionary)
- predefined_hosts._PingRequester — DECLARES_METHOD → predefined_hosts._PingRequester.clear (Runtime class dictionary)
- predefined_hosts._PingRequester — DECLARES_METHOD → predefined_hosts._PingRequester.fini (Runtime class dictionary)
- predefined_hosts._PingRequester — DECLARES_METHOD → predefined_hosts._PingRequester.request (Runtime class dictionary)
- predefined_hosts._PingRequester — DECLARES_METHOD → predefined_hosts._PingRequester.result (Runtime class dictionary)
- predefined_hosts._PingRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__autoLoginQueryCompleted (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__choiceFromRecommended (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__cleanCsisTimerCallback (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__filterRecommendedByPing (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__finishCsisQuery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__onCsisTimer (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__onPingPerformed (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveAutoLoginCSISResponse (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__receiveCsisResponse (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__sendCsisQuery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._PreDefinedHostList__startCsisTimer (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._determineRecommendHost (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList._makeHostItem (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.autoLoginQuery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.byName (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.byUrl (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.fini (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.first (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.getDefaultCSISStatus (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.getHostPingData (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.getPingResult (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.getSimpleHostsList (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.hosts (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.hostsWithRoaming (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.isRoamingPeriphery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.peripheries (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.periphery (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.predefined (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.readScriptConfig (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.requestPing (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.resetQueryResult (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.roaming (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.roamingHosts (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.setAvailablePeripheriesByRoutingGroup (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.shortList (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.startCSISUpdate (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.stopCSISUpdate (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_METHOD → predefined_hosts._PreDefinedHostList.urlIterator (Runtime class dictionary)
- predefined_hosts._PreDefinedHostList — DECLARES_PROPERTY → predefined_hosts._PreDefinedHostList.lastRoamingHosts (Runtime property descriptor)
- predefined_hosts._PreDefinedHostList — INHERITS → __builtin__.object (Runtime class __bases__)
- predefined_hosts — EXPOSES_RUNTIME_INSTANCE → predefined_hosts.PingData (Instance found in module global namespace)
- predefined_hosts — EXPOSES_RUNTIME_INSTANCE → predefined_hosts._PreDefinedHostList (Instance found in module global namespace)
- predefined_hosts — IMPORTS → BigWorld (Runtime module namespace reference)
- predefined_hosts — IMPORTS → ResMgr (Runtime module namespace reference)
- predefined_hosts — IMPORTS → constants (Runtime module namespace reference)
- predefined_hosts — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- predefined_hosts — IMPORTS → future.moves.urllib.request (Runtime module namespace reference)
- predefined_hosts — IMPORTS → helpers.i18n (Runtime module namespace reference)
- predefined_hosts — IMPORTS → operator (Runtime module namespace reference)
- predefined_hosts — IMPORTS → random (Runtime module namespace reference)
- predefined_hosts — IMPORTS → threading (Runtime module namespace reference)
- predefined_hosts — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:28Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 108 relationships.
