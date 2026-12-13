# skeletons.gui.system_messages runtime API

- Module: skeletons.gui.system_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:05Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### skeletons.gui.system_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ISystemMessages"
  ]
}

### skeletons.gui.system_messages.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.system_messages.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

### skeletons.gui.system_messages.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

### skeletons.gui.system_messages.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

### skeletons.gui.system_messages.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

### skeletons.gui.system_messages.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.system_messages.ISystemMessages"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.system_messages.ISystemMessages — DECLARES_METHOD → skeletons.gui.system_messages.ISystemMessages.destroy (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages — DECLARES_METHOD → skeletons.gui.system_messages.ISystemMessages.init (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages — DECLARES_METHOD → skeletons.gui.system_messages.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages — DECLARES_METHOD → skeletons.gui.system_messages.ISystemMessages.pushMessage (Runtime class dictionary)
- skeletons.gui.system_messages.ISystemMessages — DECLARES_PROPERTY → skeletons.gui.system_messages.ISystemMessages.proto (Runtime property descriptor)
- skeletons.gui.system_messages.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:05Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
