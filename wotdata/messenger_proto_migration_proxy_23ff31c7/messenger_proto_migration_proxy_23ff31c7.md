# messenger.proto.migration.proxy runtime API

- Module: messenger.proto.migration.proxy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:57Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### messenger.proto.migration.proxy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "MigrationProxy"
  ]
}

### messenger.proto.migration.proxy.MigrationProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_proto", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.proxy.MigrationProxy.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.proxy.MigrationProxy", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/proxy.py", 
    "first_line": 8, 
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

- messenger.proto.migration.proxy.MigrationProxy — DECLARES_METHOD → messenger.proto.migration.proxy.MigrationProxy.clear (Runtime class dictionary)
- messenger.proto.migration.proxy.MigrationProxy — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:57Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
