# gui.shared.RemoteDataDownloader runtime API

- Module: gui.shared.RemoteDataDownloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:34Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.shared.RemoteDataDownloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "LIFE_TIME", 
    "LOG_DEBUG", 
    "_HttpConnectionWorker", 
    "_HttpHostDownloader", 
    "_HttpOpenPageJob", 
    "_HttpOpenUrlJob", 
    "_LocalCache", 
    "_RemoteDataDownloader", 
    "_TIMEOUT", 
    "absolute_import", 
    "base64compat", 
    "g_remoteCache", 
    "http", 
    "httplib", 
    "local_cache", 
    "map", 
    "namedtuple", 
    "partial", 
    "threading", 
    "threads", 
    "time", 
    "time_utils", 
    "viewvalues"
  ]
}

### gui.shared.RemoteDataDownloader.LIFE_TIME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX", 
    "MIN", 
    "isExpired"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.RemoteDataDownloader.LIFE_TIME.isExpired

- Kind: method
- Signature: (cls, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader.LIFE_TIME", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader.LOG_DEBUG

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

### gui.shared.RemoteDataDownloader._HttpConnectionWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "closeConnection", 
    "getConnection", 
    "terminate"
  ], 
  "bases": [
    "helpers.threads.Worker"
  ]
}

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.closeConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.getConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.terminate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._HttpHostDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createNewWorker"
  ], 
  "bases": [
    "helpers.threads.ThreadPool"
  ]
}

### gui.shared.RemoteDataDownloader._HttpHostDownloader._createNewWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpHostDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._HttpOpenPageJob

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

### gui.shared.RemoteDataDownloader._HttpOpenPageJob.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpOpenPageJob", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._HttpOpenUrlJob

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

### gui.shared.RemoteDataDownloader._HttpOpenUrlJob.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpOpenUrlJob", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worker"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_Record", 
    "_get", 
    "_makeKey", 
    "_put", 
    "get", 
    "has", 
    "put", 
    "update"
  ], 
  "bases": [
    "helpers.local_cache.ShelfLocalCache"
  ]
}

### gui.shared.RemoteDataDownloader._LocalCache._get

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache._makeKey

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache._put

- Kind: method
- Signature: (self, key, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "key", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache.get

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache.has

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache.put

- Kind: method
- Signature: (self, tags, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tags", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._LocalCache.update

- Kind: method
- Signature: (self, tags, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tags", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_RemoteDataDownloader__cache_onRead", 
    "_RemoteDataDownloader__getFromCache", 
    "_RemoteDataDownloader__getRemoteFile", 
    "_RemoteDataDownloader__getRemoteFileByConnection", 
    "_RemoteDataDownloader__onResponseReceived", 
    "getClanEmblem32x32", 
    "getClanEmblem64x64", 
    "getClanVehicleDecal", 
    "getUrlData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__cache_onRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getFromCache

- Kind: method
- Signature: (self, poolName, page)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "poolName", 
      "page"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFile

- Kind: method
- Signature: (self, poolName, page, callback, jobType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "poolName", 
      "page", 
      "callback", 
      "jobType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFileByConnection

- Kind: method
- Signature: (self, poolName, page, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "poolName", 
      "page", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__onResponseReceived

- Kind: method
- Signature: (self, poolName, page, callback, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "poolName", 
      "page", 
      "callback", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem32x32

- Kind: method
- Signature: (self, clanDbID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem64x64

- Kind: method
- Signature: (self, clanDbID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanVehicleDecal

- Kind: method
- Signature: (self, clanDbID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clanDbID", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getUrlData

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/RemoteDataDownloader.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.RemoteDataDownloader._TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.RemoteDataDownloader.g_remoteCache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_RemoteDataDownloader__lock", 
      "type": "threading._RLock"
    }, 
    {
      "name": "_pools", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_RemoteDataDownloader__storageCache", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.RemoteDataDownloader.namedtuple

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

### gui.shared.RemoteDataDownloader.partial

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

### gui.shared.RemoteDataDownloader.viewvalues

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

- gui.shared.RemoteDataDownloader.LIFE_TIME — DECLARES_METHOD → gui.shared.RemoteDataDownloader.LIFE_TIME.isExpired (Runtime class dictionary)
- gui.shared.RemoteDataDownloader.LIFE_TIME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker — DECLARES_METHOD → gui.shared.RemoteDataDownloader._HttpConnectionWorker.closeConnection (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker — DECLARES_METHOD → gui.shared.RemoteDataDownloader._HttpConnectionWorker.getConnection (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker — DECLARES_METHOD → gui.shared.RemoteDataDownloader._HttpConnectionWorker.terminate (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpConnectionWorker — INHERITS → helpers.threads.Worker (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpHostDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._HttpHostDownloader._createNewWorker (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpHostDownloader — INHERITS → helpers.threads.ThreadPool (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpOpenPageJob — DECLARES_METHOD → gui.shared.RemoteDataDownloader._HttpOpenPageJob.doWork (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpOpenPageJob — INHERITS → helpers.threads.Job (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._HttpOpenUrlJob — DECLARES_METHOD → gui.shared.RemoteDataDownloader._HttpOpenUrlJob.doWork (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._HttpOpenUrlJob — INHERITS → helpers.threads.Job (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache._get (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache._makeKey (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache._put (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache.get (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache.has (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache.put (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — DECLARES_METHOD → gui.shared.RemoteDataDownloader._LocalCache.update (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._LocalCache — INHERITS → helpers.local_cache.ShelfLocalCache (Runtime class __bases__)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__cache_onRead (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getFromCache (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFile (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFileByConnection (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__onResponseReceived (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem32x32 (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem64x64 (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanVehicleDecal (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader.getUrlData (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader.start (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — DECLARES_METHOD → gui.shared.RemoteDataDownloader._RemoteDataDownloader.stop (Runtime class dictionary)
- gui.shared.RemoteDataDownloader._RemoteDataDownloader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader.map — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.RemoteDataDownloader — EXPOSES_RUNTIME_INSTANCE → gui.shared.RemoteDataDownloader._RemoteDataDownloader (Instance found in module global namespace)
- gui.shared.RemoteDataDownloader — IMPORTS → helpers.http (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → helpers.local_cache (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → helpers.threads (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → http.client (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → threading (Runtime module namespace reference)
- gui.shared.RemoteDataDownloader — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:34Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 43 relationships.
