# account_helpers.CustomFilesCache runtime API

- Module: account_helpers.CustomFilesCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:41Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### account_helpers.CustomFilesCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "BigWorld", 
    "CFC_OP_TYPE", 
    "CustomFilesCache", 
    "HIGHEST_PICKLE_PROTOCOL", 
    "INFINITE_QUEUE_SIZE", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "NotModifiedHandler", 
    "SoftException", 
    "ThreadPool", 
    "UnpicklingError", 
    "WorkerThread", 
    "_CACHE_VERSION", 
    "_CLIENT_VERSION", 
    "_DEFAULT_REQUEST_TIMEOUT", 
    "_LIFE_TIME_IN_MEMORY", 
    "_LOG_EXECUTING_TIME", 
    "_MAX_LIFE_TIME", 
    "_MIN_LIFE_TIME", 
    "_getClientVersion", 
    "absolute_import", 
    "base64compat", 
    "binascii", 
    "error", 
    "getFullClientVersion", 
    "getSafeDstUTCTime", 
    "isPlayerAccount", 
    "listitems", 
    "makeHttpTime", 
    "os", 
    "parseHttpTime", 
    "partial", 
    "provider", 
    "queue", 
    "random", 
    "request", 
    "response", 
    "safeCancelCallback", 
    "threading", 
    "time", 
    "unicode_from_utf8", 
    "viewitems"
  ]
}

### account_helpers.CustomFilesCache.CFC_OP_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CHECK", 
    "DOWNLOAD", 
    "READ", 
    "WRITE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.CustomFilesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_CustomFilesCache__checkFile", 
    "_CustomFilesCache__get", 
    "_CustomFilesCache__idle", 
    "_CustomFilesCache__onCheckFile", 
    "_CustomFilesCache__onPostTask", 
    "_CustomFilesCache__onReadLocalFile", 
    "_CustomFilesCache__onReadRemoteFile", 
    "_CustomFilesCache__onWriteCache", 
    "_CustomFilesCache__postTask", 
    "_CustomFilesCache__prepareCache", 
    "_CustomFilesCache__readLocalFile", 
    "_CustomFilesCache__readRemoteFile", 
    "_CustomFilesCache__startTimer", 
    "_CustomFilesCache__writeCache", 
    "close", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__checkFile

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__idle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onCheckFile

- Kind: method
- Signature: (self, url, showImmediately, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onPostTask

- Kind: method
- Signature: (self, url, invokeAndReleaseCallbacks, remote_file)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadLocalFile

- Kind: method
- Signature: (self, url, showImmediately)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadRemoteFile

- Kind: method
- Signature: (self, url, showImmediately, modified_time, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onWriteCache

- Kind: method
- Signature: (self, name, packet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__postTask

- Kind: method
- Signature: (self, url, remote_file, invokeAndReleaseCallbacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__prepareCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readLocalFile

- Kind: method
- Signature: (self, url, showImmediately)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readRemoteFile

- Kind: method
- Signature: (self, url, modified_time, showImmediately, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__startTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__writeCache

- Kind: method
- Signature: (self, name, packet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.CustomFilesCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.CustomFilesCache"
}

### account_helpers.CustomFilesCache.HIGHEST_PICKLE_PROTOCOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache.INFINITE_QUEUE_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.NotModifiedHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "http_error_304"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### account_helpers.CustomFilesCache.NotModifiedHandler.http_error_304

- Kind: method
- Signature: (self, req, fp, code, message, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.NotModifiedHandler"
}

### account_helpers.CustomFilesCache.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### account_helpers.CustomFilesCache.ThreadPool

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "add_task", 
    "close", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.ThreadPool.add_task

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.ThreadPool"
}

### account_helpers.CustomFilesCache.ThreadPool.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.ThreadPool"
}

### account_helpers.CustomFilesCache.ThreadPool.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.ThreadPool"
}

### account_helpers.CustomFilesCache.UnpicklingError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "pickle.PickleError"
  ]
}

### account_helpers.CustomFilesCache.WorkerThread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_WorkerThread__run", 
    "add_task", 
    "close", 
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### account_helpers.CustomFilesCache.WorkerThread._WorkerThread__run

- Kind: method
- Signature: (self, callback, **_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache.WorkerThread.add_task

- Kind: method
- Signature: (self, task)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache.WorkerThread.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache.WorkerThread.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.CustomFilesCache.WorkerThread"
}

### account_helpers.CustomFilesCache._CACHE_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._CLIENT_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### account_helpers.CustomFilesCache._DEFAULT_REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._LIFE_TIME_IN_MEMORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._LOG_EXECUTING_TIME

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache._MAX_LIFE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._MIN_LIFE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.CustomFilesCache._getClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.getFullClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.getSafeDstUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.makeHttpTime

- Kind: function
- Signature: (dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.parseHttpTime

- Kind: function
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.CustomFilesCache.safeCancelCallback

- Kind: function
- Signature: (callbackID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.CustomFilesCache.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- account_helpers.CustomFilesCache.CFC_OP_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__checkFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__get (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__idle (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onCheckFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onPostTask (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadLocalFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onReadRemoteFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__onWriteCache (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__postTask (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__prepareCache (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readLocalFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__readRemoteFile (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__startTimer (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache._CustomFilesCache__writeCache (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache.close (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — DECLARES_METHOD → account_helpers.CustomFilesCache.CustomFilesCache.get (Runtime class dictionary)
- account_helpers.CustomFilesCache.CustomFilesCache — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache.NotModifiedHandler — DECLARES_METHOD → account_helpers.CustomFilesCache.NotModifiedHandler.http_error_304 (Runtime class dictionary)
- account_helpers.CustomFilesCache.NotModifiedHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- account_helpers.CustomFilesCache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- account_helpers.CustomFilesCache.ThreadPool — DECLARES_METHOD → account_helpers.CustomFilesCache.ThreadPool.add_task (Runtime class dictionary)
- account_helpers.CustomFilesCache.ThreadPool — DECLARES_METHOD → account_helpers.CustomFilesCache.ThreadPool.close (Runtime class dictionary)
- account_helpers.CustomFilesCache.ThreadPool — DECLARES_METHOD → account_helpers.CustomFilesCache.ThreadPool.start (Runtime class dictionary)
- account_helpers.CustomFilesCache.ThreadPool — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache.UnpicklingError — INHERITS → pickle.PickleError (Runtime class __bases__)
- account_helpers.CustomFilesCache.WorkerThread — DECLARES_METHOD → account_helpers.CustomFilesCache.WorkerThread._WorkerThread__run (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread — DECLARES_METHOD → account_helpers.CustomFilesCache.WorkerThread.add_task (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread — DECLARES_METHOD → account_helpers.CustomFilesCache.WorkerThread.close (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread — DECLARES_METHOD → account_helpers.CustomFilesCache.WorkerThread.run (Runtime class dictionary)
- account_helpers.CustomFilesCache.WorkerThread — INHERITS → threading.Thread (Runtime class __bases__)
- account_helpers.CustomFilesCache.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.CustomFilesCache — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → binascii (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → future.moves.queue (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → future.moves.urllib.error (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → future.moves.urllib.request (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → future.moves.urllib.response (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → os (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → random (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → shelve (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → threading (Runtime module namespace reference)
- account_helpers.CustomFilesCache — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 44 relationships.
- 2026-12-13T12:13:41Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 44 relationships.
