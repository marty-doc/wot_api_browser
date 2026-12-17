# persistent_data_cache_common.caches runtime API

- Module: persistent_data_cache_common.caches
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:13Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.caches

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AsyncReturn", 
    "BasePDCache", 
    "BrokenPromiseError", 
    "DEFAULT_SAVING_TIMEOUT", 
    "DefaultPDCache", 
    "MeasureExecutionTime", 
    "SavingCacheCanceledException", 
    "SavingCacheFailedException", 
    "SoftException", 
    "TimeoutError", 
    "_SavingPDCStates", 
    "absolute_import", 
    "cached_data", 
    "enum", 
    "forwardAsFuture", 
    "getLogger", 
    "os", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### persistent_data_cache_common.caches.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### persistent_data_cache_common.caches.BasePDCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_cachedData", 
    "_config", 
    "_deleteFile", 
    "_destroyed", 
    "_events", 
    "_getCachedData", 
    "_isFileExist", 
    "_loadCachedData", 
    "_logger", 
    "_save", 
    "_saveCachedData", 
    "_savingState", 
    "_tryToDeleteCacheFile", 
    "_tryToLoadCachedData", 
    "_tryToSaveCachedData", 
    "_tryToSerializeData", 
    "destroy", 
    "load", 
    "save", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.caches.BasePDCache._deleteFile

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._getCachedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._isFileExist

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._loadCachedData

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache_common.caches.BasePDCache._saveCachedData

- Kind: method
- Signature: (self, filePath, cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filePath", 
      "cachedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._tryToDeleteCacheFile

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._tryToLoadCachedData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache_common.caches.BasePDCache._tryToSaveCachedData

- Kind: method
- Signature: (self, filePath, cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filePath", 
      "cachedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache._tryToSerializeData

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache.load

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BasePDCache.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache_common.caches.BasePDCache.unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.BasePDCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.BrokenPromiseError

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

### persistent_data_cache_common.caches.DEFAULT_SAVING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### persistent_data_cache_common.caches.DefaultPDCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_deleteFile", 
    "_isFileExist", 
    "_loadCachedData", 
    "_saveCachedData"
  ], 
  "bases": [
    "persistent_data_cache_common.caches.BasePDCache"
  ]
}

### persistent_data_cache_common.caches.DefaultPDCache._deleteFile

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.DefaultPDCache._isFileExist

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.DefaultPDCache._loadCachedData

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.DefaultPDCache._saveCachedData

- Kind: method
- Signature: (self, filePath, cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.DefaultPDCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filePath", 
      "cachedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/caches.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.MeasureExecutionTime

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createMetricName", 
    "_logger", 
    "_metricName", 
    "_totalTime", 
    "printTotalTime", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.caches.MeasureExecutionTime._createMetricName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.MeasureExecutionTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.MeasureExecutionTime.printTotalTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.MeasureExecutionTime", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.MeasureExecutionTime.start

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.caches.MeasureExecutionTime", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### persistent_data_cache_common.caches.SavingCacheCanceledException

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

### persistent_data_cache_common.caches.SavingCacheFailedException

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

### persistent_data_cache_common.caches.SoftException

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

### persistent_data_cache_common.caches.TimeoutError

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

### persistent_data_cache_common.caches._SavingPDCStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CANCELED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### persistent_data_cache_common.caches.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.getLogger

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
    "filename": "scripts/common/persistent_data_cache_common/common.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.caches.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- persistent_data_cache_common.caches.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._getCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._save (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._tryToDeleteCacheFile (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._tryToLoadCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._tryToSaveCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache._tryToSerializeData (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache.destroy (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache.load (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache.save (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — DECLARES_METHOD → persistent_data_cache_common.caches.BasePDCache.unload (Runtime class dictionary)
- persistent_data_cache_common.caches.BasePDCache — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.caches.BrokenPromiseError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache_common.caches.DefaultPDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache_common.caches.DefaultPDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache_common.caches.DefaultPDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache_common.caches.DefaultPDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache_common.caches.DefaultPDCache — INHERITS → persistent_data_cache_common.caches.BasePDCache (Runtime class __bases__)
- persistent_data_cache_common.caches.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.caches.MeasureExecutionTime._createMetricName (Runtime class dictionary)
- persistent_data_cache_common.caches.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.caches.MeasureExecutionTime.printTotalTime (Runtime class dictionary)
- persistent_data_cache_common.caches.MeasureExecutionTime — DECLARES_METHOD → persistent_data_cache_common.caches.MeasureExecutionTime.start (Runtime class dictionary)
- persistent_data_cache_common.caches.MeasureExecutionTime — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.caches.SavingCacheCanceledException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches.SavingCacheFailedException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- persistent_data_cache_common.caches.TimeoutError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- persistent_data_cache_common.caches._SavingPDCStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- persistent_data_cache_common.caches — IMPORTS → enum (Runtime module namespace reference)
- persistent_data_cache_common.caches — IMPORTS → os (Runtime module namespace reference)
- persistent_data_cache_common.caches — IMPORTS → persistent_data_cache_common.cached_data (Runtime module namespace reference)
- persistent_data_cache_common.caches — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:13Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 35 relationships.
