# persistent_data_cache.caches runtime API

- Module: persistent_data_cache.caches
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:12Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### persistent_data_cache.caches

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_SAVING_TIMEOUT", 
    "DefaultPDCache", 
    "Job", 
    "ThreadPool", 
    "ThreadSavingPDCache", 
    "_ThreadJob", 
    "_logger", 
    "absolute_import", 
    "getLogger", 
    "partial", 
    "typing", 
    "wg_async"
  ]
}

### persistent_data_cache.caches.DEFAULT_SAVING_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### persistent_data_cache.caches.DefaultPDCache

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

### persistent_data_cache.caches.DefaultPDCache._deleteFile

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache", 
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

### persistent_data_cache.caches.DefaultPDCache._isFileExist

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache", 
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

### persistent_data_cache.caches.DefaultPDCache._loadCachedData

- Kind: method
- Signature: (self, filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache", 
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

### persistent_data_cache.caches.DefaultPDCache._saveCachedData

- Kind: method
- Signature: (self, filePath, cachedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.DefaultPDCache", 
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

### persistent_data_cache.caches.Job

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.caches.Job.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.Job", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/threads.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadPool

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createNewWorker", 
    "isRunning", 
    "putJob", 
    "putLowPriorityJob", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache.caches.ThreadPool._createNewWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadPool", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/threads.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadPool.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "persistent_data_cache.caches.ThreadPool"
}

### persistent_data_cache.caches.ThreadPool.putJob

- Kind: method
- Signature: (self, job)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadPool", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "job"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/threads.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadPool.putLowPriorityJob

- Kind: method
- Signature: (self, job)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadPool", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "job"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/threads.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadPool.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadPool", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/threads.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadPool.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadPool", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/threads.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadSavingPDCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_startJob", 
    "_threadWorker", 
    "_tryToDeleteCacheFile", 
    "_tryToSaveCachedData", 
    "_tryToSerializeData", 
    "destroy", 
    "save"
  ], 
  "bases": [
    "persistent_data_cache_common.caches.DefaultPDCache"
  ]
}

### persistent_data_cache.caches.ThreadSavingPDCache._startJob

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "func", 
      "callback", 
      "errorResult"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/persistent_data_cache/caches.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadSavingPDCache._tryToDeleteCacheFile

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache", 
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

### persistent_data_cache.caches.ThreadSavingPDCache._tryToSaveCachedData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache", 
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

### persistent_data_cache.caches.ThreadSavingPDCache._tryToSerializeData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache", 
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

### persistent_data_cache.caches.ThreadSavingPDCache.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/caches.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches.ThreadSavingPDCache.save

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches.ThreadSavingPDCache", 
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

### persistent_data_cache.caches._ThreadJob

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "doWork"
  ], 
  "bases": [
    "helpers.threads.Job"
  ]
}

### persistent_data_cache.caches._ThreadJob.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache.caches._ThreadJob", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/persistent_data_cache/caches.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache.caches._logger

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

### persistent_data_cache.caches.getLogger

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

### persistent_data_cache.caches.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- persistent_data_cache.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.caches.DefaultPDCache._deleteFile (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.caches.DefaultPDCache._isFileExist (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.caches.DefaultPDCache._loadCachedData (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache — DECLARES_METHOD → persistent_data_cache.caches.DefaultPDCache._saveCachedData (Runtime class dictionary)
- persistent_data_cache.caches.DefaultPDCache — INHERITS → persistent_data_cache_common.caches.BasePDCache (Runtime class __bases__)
- persistent_data_cache.caches.Job — DECLARES_METHOD → persistent_data_cache.caches.Job.doWork (Runtime class dictionary)
- persistent_data_cache.caches.Job — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.caches.ThreadPool — DECLARES_METHOD → persistent_data_cache.caches.ThreadPool._createNewWorker (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool — DECLARES_METHOD → persistent_data_cache.caches.ThreadPool.putJob (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool — DECLARES_METHOD → persistent_data_cache.caches.ThreadPool.putLowPriorityJob (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool — DECLARES_METHOD → persistent_data_cache.caches.ThreadPool.start (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool — DECLARES_METHOD → persistent_data_cache.caches.ThreadPool.stop (Runtime class dictionary)
- persistent_data_cache.caches.ThreadPool — DECLARES_PROPERTY → persistent_data_cache.caches.ThreadPool.isRunning (Runtime property descriptor)
- persistent_data_cache.caches.ThreadPool — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.caches.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.caches.ThreadSavingPDCache._startJob (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.caches.ThreadSavingPDCache._tryToDeleteCacheFile (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.caches.ThreadSavingPDCache._tryToSaveCachedData (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.caches.ThreadSavingPDCache._tryToSerializeData (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.caches.ThreadSavingPDCache.destroy (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache — DECLARES_METHOD → persistent_data_cache.caches.ThreadSavingPDCache.save (Runtime class dictionary)
- persistent_data_cache.caches.ThreadSavingPDCache — INHERITS → persistent_data_cache_common.caches.DefaultPDCache (Runtime class __bases__)
- persistent_data_cache.caches._ThreadJob — DECLARES_METHOD → persistent_data_cache.caches._ThreadJob.doWork (Runtime class dictionary)
- persistent_data_cache.caches._ThreadJob — INHERITS → helpers.threads.Job (Runtime class __bases__)
- persistent_data_cache.caches.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache.caches — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- persistent_data_cache.caches — IMPORTS → BigWorld (Runtime module namespace reference)
- persistent_data_cache.caches — IMPORTS → typing (Runtime module namespace reference)
- persistent_data_cache.caches — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:12Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 28 relationships.
