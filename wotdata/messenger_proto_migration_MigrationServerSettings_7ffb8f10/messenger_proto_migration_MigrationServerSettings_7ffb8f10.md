# messenger.proto.migration.MigrationServerSettings runtime API

- Module: messenger.proto.migration.MigrationServerSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:06:55Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### messenger.proto.migration.MigrationServerSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IProtoSettings", 
    "MigrationServerSettings", 
    "absolute_import"
  ]
}

### messenger.proto.migration.MigrationServerSettings.IProtoSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clear", 
    "isEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.migration.MigrationServerSettings.IProtoSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.MigrationServerSettings.IProtoSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.MigrationServerSettings.IProtoSettings.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.IProtoSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/interfaces.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.proto.migration.MigrationServerSettings.MigrationServerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isEnabled"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoSettings"
  ]
}

### messenger.proto.migration.MigrationServerSettings.MigrationServerSettings.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.migration.MigrationServerSettings.MigrationServerSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/migration/MigrationServerSettings.py", 
    "first_line": 11, 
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

- messenger.proto.migration.MigrationServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.migration.MigrationServerSettings.IProtoSettings.clear (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.migration.MigrationServerSettings.IProtoSettings.isEnabled (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.IProtoSettings — DECLARES_METHOD → messenger.proto.migration.MigrationServerSettings.IProtoSettings.update (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.IProtoSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.MigrationServerSettings.MigrationServerSettings — DECLARES_METHOD → messenger.proto.migration.MigrationServerSettings.MigrationServerSettings.isEnabled (Runtime class dictionary)
- messenger.proto.migration.MigrationServerSettings.MigrationServerSettings — INHERITS → messenger.proto.interfaces.IProtoSettings (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:06:55Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
