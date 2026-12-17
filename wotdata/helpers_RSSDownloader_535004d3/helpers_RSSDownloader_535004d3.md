# helpers.RSSDownloader runtime API

- Module: helpers.RSSDownloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:50Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### helpers.RSSDownloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_WARNING", 
    "RSSDownloader", 
    "_WorkerThread", 
    "absolute_import", 
    "feedparser", 
    "g_downloader", 
    "helpers", 
    "init", 
    "threading"
  ]
}

### helpers.RSSDownloader.LOG_CURRENT_EXCEPTION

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

### helpers.RSSDownloader.LOG_WARNING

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

### helpers.RSSDownloader.RSSDownloader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "UPDATE_INTERVAL", 
    "_RSSDownloader__update", 
    "destroy", 
    "download", 
    "isBusy", 
    "lastRSS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.RSSDownloader.RSSDownloader._RSSDownloader__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.RSSDownloader.RSSDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/RSSDownloader.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.RSSDownloader.RSSDownloader.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.RSSDownloader.RSSDownloader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/RSSDownloader.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.RSSDownloader.RSSDownloader.download

- Kind: method
- Signature: (self, callback, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.RSSDownloader.RSSDownloader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/RSSDownloader.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.RSSDownloader.RSSDownloader.isBusy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

### helpers.RSSDownloader.RSSDownloader.lastRSS

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.RSSDownloader.RSSDownloader"
}

### helpers.RSSDownloader._WorkerThread

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "run"
  ], 
  "bases": [
    "threading.Thread"
  ]
}

### helpers.RSSDownloader._WorkerThread.run

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.RSSDownloader._WorkerThread", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/RSSDownloader.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.RSSDownloader.g_downloader

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_RSSDownloader__lastRSS", 
      "type": "helpers.feedparser.FeedParserDict"
    }, 
    {
      "name": "_RSSDownloader__onCompleteCallbacks", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_RSSDownloader__thread", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_RSSDownloader__lastDownloadTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_RSSDownloader__cbID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "helpers.RSSDownloader.RSSDownloader"
}

### helpers.RSSDownloader.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/RSSDownloader.py", 
    "first_line": 108, 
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

- helpers.RSSDownloader.RSSDownloader — DECLARES_METHOD → helpers.RSSDownloader.RSSDownloader._RSSDownloader__update (Runtime class dictionary)
- helpers.RSSDownloader.RSSDownloader — DECLARES_METHOD → helpers.RSSDownloader.RSSDownloader.destroy (Runtime class dictionary)
- helpers.RSSDownloader.RSSDownloader — DECLARES_METHOD → helpers.RSSDownloader.RSSDownloader.download (Runtime class dictionary)
- helpers.RSSDownloader.RSSDownloader — DECLARES_PROPERTY → helpers.RSSDownloader.RSSDownloader.isBusy (Runtime property descriptor)
- helpers.RSSDownloader.RSSDownloader — DECLARES_PROPERTY → helpers.RSSDownloader.RSSDownloader.lastRSS (Runtime property descriptor)
- helpers.RSSDownloader.RSSDownloader — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.RSSDownloader._WorkerThread — DECLARES_METHOD → helpers.RSSDownloader._WorkerThread.run (Runtime class dictionary)
- helpers.RSSDownloader._WorkerThread — INHERITS → threading.Thread (Runtime class __bases__)
- helpers.RSSDownloader — EXPOSES_RUNTIME_INSTANCE → helpers.RSSDownloader.RSSDownloader (Instance found in module global namespace)
- helpers.RSSDownloader — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.RSSDownloader — IMPORTS → helpers (Runtime module namespace reference)
- helpers.RSSDownloader — IMPORTS → helpers.feedparser (Runtime module namespace reference)
- helpers.RSSDownloader — IMPORTS → threading (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:50Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
