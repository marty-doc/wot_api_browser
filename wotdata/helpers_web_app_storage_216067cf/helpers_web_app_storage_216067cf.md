# helpers.web.app_storage runtime API

- Module: helpers.web.app_storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:04Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### helpers.web.app_storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ApplicationStorage", 
    "AsynchFileStorage", 
    "BigWorld", 
    "IStorage", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "_CACHE_WARNING_GAP_IN_MB", 
    "_WriteFileJob", 
    "_expectDir", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "os", 
    "partial", 
    "shutil", 
    "threads", 
    "unicode_from_utf8", 
    "viewvalues"
  ]
}

### helpers.web.app_storage.ApplicationStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addApp", 
    "addAppFile", 
    "close", 
    "getApp", 
    "getAppFiles", 
    "getApps", 
    "isAppFileExist", 
    "isFileExist", 
    "load", 
    "removeApp", 
    "removeAppFile", 
    "restartWorker", 
    "rootDirPath", 
    "stopWorker", 
    "stopped"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.web.app_storage.ApplicationStorage.addApp

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.addAppFile

- Kind: method
- Signature: (self, appName, key, data, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appName", 
      "key", 
      "data", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.getApp

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.getAppFiles

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.getApps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.isAppFileExist

- Kind: method
- Signature: (self, appName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appName", 
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.isFileExist

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.removeApp

- Kind: method
- Signature: (self, appName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.removeAppFile

- Kind: method
- Signature: (self, appName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appName", 
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.restartWorker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "workersLimit", 
      "queueLimit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.rootDirPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.ApplicationStorage.stopWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.ApplicationStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.ApplicationStorage.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.web.app_storage.ApplicationStorage"
}

### helpers.web.app_storage.AsynchFileStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AsynchFileStorage__write", 
    "add", 
    "close", 
    "getAll", 
    "isStored", 
    "remove", 
    "setWorker"
  ], 
  "bases": [
    "helpers.web.storage.IStorage"
  ]
}

### helpers.web.app_storage.AsynchFileStorage._AsynchFileStorage__write

- Kind: method
- Signature: (self, filename, data, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filename", 
      "data", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.AsynchFileStorage.add

- Kind: method
- Signature: (self, name, data, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.AsynchFileStorage.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.AsynchFileStorage.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.AsynchFileStorage.isStored

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.AsynchFileStorage.remove

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.AsynchFileStorage.setWorker

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.AsynchFileStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.IStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "add", 
    "close", 
    "getAll", 
    "isStored", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.web.app_storage.IStorage.add

- Kind: method
- Signature: (self, name, data, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.IStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.IStorage.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.IStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.IStorage.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.IStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.IStorage.isStored

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.IStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.IStorage.remove

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage.IStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.LOG_CURRENT_EXCEPTION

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

### helpers.web.app_storage.SoftException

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

### helpers.web.app_storage._CACHE_WARNING_GAP_IN_MB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.web.app_storage._WriteFileJob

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

### helpers.web.app_storage._WriteFileJob.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.app_storage._WriteFileJob", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage._expectDir

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/app_storage.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage._logger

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

### helpers.web.app_storage.partial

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

### helpers.web.app_storage.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "utf8str", 
      "unicodeNormalForm"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "NFKC"
    ], 
    "filename": "scripts/common/external_strings_utils.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.app_storage.viewvalues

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

- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.addApp (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.addAppFile (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.close (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.getApp (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.getAppFiles (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.getApps (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.isAppFileExist (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.isFileExist (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.load (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.removeApp (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.removeAppFile (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.restartWorker (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_METHOD → helpers.web.app_storage.ApplicationStorage.stopWorker (Runtime class dictionary)
- helpers.web.app_storage.ApplicationStorage — DECLARES_PROPERTY → helpers.web.app_storage.ApplicationStorage.rootDirPath (Runtime property descriptor)
- helpers.web.app_storage.ApplicationStorage — DECLARES_PROPERTY → helpers.web.app_storage.ApplicationStorage.stopped (Runtime property descriptor)
- helpers.web.app_storage.ApplicationStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage._AsynchFileStorage__write (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage.add (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage.close (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage.getAll (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage.isStored (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage.remove (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — DECLARES_METHOD → helpers.web.app_storage.AsynchFileStorage.setWorker (Runtime class dictionary)
- helpers.web.app_storage.AsynchFileStorage — INHERITS → helpers.web.storage.IStorage (Runtime class __bases__)
- helpers.web.app_storage.IStorage — DECLARES_METHOD → helpers.web.app_storage.IStorage.add (Runtime class dictionary)
- helpers.web.app_storage.IStorage — DECLARES_METHOD → helpers.web.app_storage.IStorage.close (Runtime class dictionary)
- helpers.web.app_storage.IStorage — DECLARES_METHOD → helpers.web.app_storage.IStorage.getAll (Runtime class dictionary)
- helpers.web.app_storage.IStorage — DECLARES_METHOD → helpers.web.app_storage.IStorage.isStored (Runtime class dictionary)
- helpers.web.app_storage.IStorage — DECLARES_METHOD → helpers.web.app_storage.IStorage.remove (Runtime class dictionary)
- helpers.web.app_storage.IStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.web.app_storage.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.web.app_storage._WriteFileJob — DECLARES_METHOD → helpers.web.app_storage._WriteFileJob.doWork (Runtime class dictionary)
- helpers.web.app_storage._WriteFileJob — INHERITS → helpers.threads.Job (Runtime class __bases__)
- helpers.web.app_storage.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.web.app_storage — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.web.app_storage — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.web.app_storage — IMPORTS → helpers.threads (Runtime module namespace reference)
- helpers.web.app_storage — IMPORTS → logging (Runtime module namespace reference)
- helpers.web.app_storage — IMPORTS → os (Runtime module namespace reference)
- helpers.web.app_storage — IMPORTS → shutil (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:04Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 40 relationships.
