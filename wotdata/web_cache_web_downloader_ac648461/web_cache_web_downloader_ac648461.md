# web.cache.web_downloader runtime API

- Module: web.cache.web_downloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:22Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### web.cache.web_downloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IDownloader", 
    "WebDownloader", 
    "_HttpOpenUrlJob", 
    "absolute_import", 
    "nextTick", 
    "partial", 
    "threads", 
    "time"
  ]
}

### web.cache.web_downloader.IDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "close", 
    "download", 
    "downloadLowPriority", 
    "stopped"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.cache.web_downloader.IDownloader.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.IDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/downloader.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.IDownloader.download

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.IDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/downloader.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.IDownloader.downloadLowPriority

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.IDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/downloader.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.IDownloader.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_downloader.IDownloader"
}

### web.cache.web_downloader.WebDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_WebDownloader__onDownload", 
    "close", 
    "download", 
    "downloadLowPriority", 
    "setPause", 
    "stopped"
  ], 
  "bases": [
    "helpers.web.downloader.IDownloader"
  ]
}

### web.cache.web_downloader.WebDownloader._WebDownloader__onDownload

- Kind: method
- Signature: (self, url, callback, data, lastModified, expires)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.WebDownloader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "url", 
      "callback", 
      "data", 
      "lastModified", 
      "expires"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.WebDownloader.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.WebDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.WebDownloader.download

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.WebDownloader.downloadLowPriority

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.WebDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "url", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.WebDownloader.setPause

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader.WebDownloader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/cache/web_downloader.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.WebDownloader.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.cache.web_downloader.WebDownloader"
}

### web.cache.web_downloader._HttpOpenUrlJob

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

### web.cache.web_downloader._HttpOpenUrlJob.doWork

- Kind: method
- Signature: (self, worker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.cache.web_downloader._HttpOpenUrlJob", 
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

### web.cache.web_downloader.nextTick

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.cache.web_downloader.partial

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

- web.cache.web_downloader.IDownloader — DECLARES_METHOD → web.cache.web_downloader.IDownloader.close (Runtime class dictionary)
- web.cache.web_downloader.IDownloader — DECLARES_METHOD → web.cache.web_downloader.IDownloader.download (Runtime class dictionary)
- web.cache.web_downloader.IDownloader — DECLARES_METHOD → web.cache.web_downloader.IDownloader.downloadLowPriority (Runtime class dictionary)
- web.cache.web_downloader.IDownloader — DECLARES_PROPERTY → web.cache.web_downloader.IDownloader.stopped (Runtime property descriptor)
- web.cache.web_downloader.IDownloader — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_downloader.WebDownloader — DECLARES_METHOD → web.cache.web_downloader.WebDownloader._WebDownloader__onDownload (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader — DECLARES_METHOD → web.cache.web_downloader.WebDownloader.close (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader — DECLARES_METHOD → web.cache.web_downloader.WebDownloader.download (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader — DECLARES_METHOD → web.cache.web_downloader.WebDownloader.downloadLowPriority (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader — DECLARES_METHOD → web.cache.web_downloader.WebDownloader.setPause (Runtime class dictionary)
- web.cache.web_downloader.WebDownloader — DECLARES_PROPERTY → web.cache.web_downloader.WebDownloader.stopped (Runtime property descriptor)
- web.cache.web_downloader.WebDownloader — INHERITS → helpers.web.downloader.IDownloader (Runtime class __bases__)
- web.cache.web_downloader._HttpOpenUrlJob — DECLARES_METHOD → web.cache.web_downloader._HttpOpenUrlJob.doWork (Runtime class dictionary)
- web.cache.web_downloader._HttpOpenUrlJob — INHERITS → helpers.threads.Job (Runtime class __bases__)
- web.cache.web_downloader.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- web.cache.web_downloader — IMPORTS → helpers.threads (Runtime module namespace reference)
- web.cache.web_downloader — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:22Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
