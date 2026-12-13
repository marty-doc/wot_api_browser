# messenger.proto.notations runtime API

- Module: messenger.proto.notations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:27Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### messenger.proto.notations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "LOG_NOTE", 
    "PROTO_TYPE_NAMES", 
    "_profile", 
    "absolute_import", 
    "contacts", 
    "g_settings"
  ]
}

### messenger.proto.notations.LOG_NOTE

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.proto.notations._profile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isEnabled", 
    "log"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.proto.notations._profile.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.notations._profile"
}

### messenger.proto.notations._profile.log

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.notations._profile"
}

### messenger.proto.notations.contacts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isEnabled", 
    "log"
  ], 
  "bases": [
    "messenger.proto.notations._profile"
  ]
}

### messenger.proto.notations.contacts.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.notations.contacts"
}

### messenger.proto.notations.contacts.log

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.proto.notations.contacts"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.proto.notations._profile — DECLARES_METHOD → messenger.proto.notations._profile.isEnabled (Runtime class dictionary)
- messenger.proto.notations._profile — DECLARES_METHOD → messenger.proto.notations._profile.log (Runtime class dictionary)
- messenger.proto.notations._profile — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.proto.notations.contacts — DECLARES_METHOD → messenger.proto.notations.contacts.isEnabled (Runtime class dictionary)
- messenger.proto.notations.contacts — DECLARES_METHOD → messenger.proto.notations.contacts.log (Runtime class dictionary)
- messenger.proto.notations.contacts — INHERITS → messenger.proto.notations._profile (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:27Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 6 relationships.
