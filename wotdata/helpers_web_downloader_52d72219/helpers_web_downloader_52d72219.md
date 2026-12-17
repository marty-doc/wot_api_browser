# helpers.web.downloader runtime API

- Module: helpers.web.downloader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:05Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### helpers.web.downloader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IDownloader"
  ]
}

### helpers.web.downloader.IDownloader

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

### helpers.web.downloader.IDownloader.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.downloader.IDownloader", 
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

### helpers.web.downloader.IDownloader.download

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.downloader.IDownloader", 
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

### helpers.web.downloader.IDownloader.downloadLowPriority

- Kind: method
- Signature: (self, url, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.downloader.IDownloader", 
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

### helpers.web.downloader.IDownloader.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.web.downloader.IDownloader"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.web.downloader.IDownloader — DECLARES_METHOD → helpers.web.downloader.IDownloader.close (Runtime class dictionary)
- helpers.web.downloader.IDownloader — DECLARES_METHOD → helpers.web.downloader.IDownloader.download (Runtime class dictionary)
- helpers.web.downloader.IDownloader — DECLARES_METHOD → helpers.web.downloader.IDownloader.downloadLowPriority (Runtime class dictionary)
- helpers.web.downloader.IDownloader — DECLARES_PROPERTY → helpers.web.downloader.IDownloader.stopped (Runtime property descriptor)
- helpers.web.downloader.IDownloader — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:05Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
