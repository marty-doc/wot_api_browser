# gui.shared.RemoteDataDownloader runtime API

- Module: gui.shared.RemoteDataDownloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:30Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.shared.RemoteDataDownloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "attribute_count": 7, 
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
  "owner_class": "gui.shared.RemoteDataDownloader.LIFE_TIME"
}

### gui.shared.RemoteDataDownloader.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.RemoteDataDownloader._HttpConnectionWorker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker"
}

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.getConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker"
}

### gui.shared.RemoteDataDownloader._HttpConnectionWorker.terminate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._HttpConnectionWorker"
}

### gui.shared.RemoteDataDownloader._HttpHostDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.RemoteDataDownloader._HttpHostDownloader"
}

### gui.shared.RemoteDataDownloader._HttpOpenPageJob

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.RemoteDataDownloader._HttpOpenPageJob"
}

### gui.shared.RemoteDataDownloader._HttpOpenUrlJob

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "gui.shared.RemoteDataDownloader._HttpOpenUrlJob"
}

### gui.shared.RemoteDataDownloader._LocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._LocalCache._makeKey

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._LocalCache._put

- Kind: method
- Signature: (self, key, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._LocalCache.get

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._LocalCache.has

- Kind: method
- Signature: (self, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._LocalCache.put

- Kind: method
- Signature: (self, tags, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._LocalCache.update

- Kind: method
- Signature: (self, tags, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._LocalCache"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getFromCache

- Kind: method
- Signature: (self, poolName, page)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFile

- Kind: method
- Signature: (self, poolName, page, callback, jobType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__getRemoteFileByConnection

- Kind: method
- Signature: (self, poolName, page, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader._RemoteDataDownloader__onResponseReceived

- Kind: method
- Signature: (self, poolName, page, callback, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem32x32

- Kind: method
- Signature: (self, clanDbID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanEmblem64x64

- Kind: method
- Signature: (self, clanDbID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getClanVehicleDecal

- Kind: method
- Signature: (self, clanDbID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.getUrlData

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
}

### gui.shared.RemoteDataDownloader._RemoteDataDownloader.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.RemoteDataDownloader._RemoteDataDownloader"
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
  "attribute_count": 5, 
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
  "callable": true
}

### gui.shared.RemoteDataDownloader.partial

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

### gui.shared.RemoteDataDownloader.viewvalues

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

- 2026-12-13T12:30:30Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 43 relationships.
